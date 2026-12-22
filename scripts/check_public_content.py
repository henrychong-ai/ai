#!/usr/bin/env python3
"""Stop private details from reaching this public repository.

    python3 scripts/check_public_content.py                    every tracked file
    python3 scripts/check_public_content.py --staged           the index (pre-commit)
    python3 scripts/check_public_content.py --message FILE     a commit message (commit-msg)
    python3 scripts/check_public_content.py --pre-push         outgoing commits, refs on stdin

Generic rules are built in. Private words live in files outside the repository, named by
`git config --add publiccheck.terms PATH`. In those files each line is a case-insensitive
regex, a line starting with # is a comment, `@names-in DIR` blocks the names found in DIR,
and `@allow NAME` exempts one. Findings never repeat the matched text.

Exit codes: 0 clean, 1 findings, 2 could not run (for example, a configured list is missing).
"""

import os
import re
import subprocess
import sys
from pathlib import Path

GENERIC = [
    (
        r"/(?:Users|home)/(?!(?:you|your[\w-]*|user|username|name|me|shared|runner|app|node)\b)"
        r"[A-Za-z][\w.-]*/",
        "home folder path",
    ),
    (r"\b[a-z0-9-]+\.(?!your|example)[a-z0-9-]+\.ts\.net\b", "private network host"),
    (
        r"\bvimeo\.com/(?:video/)?(?!123456789)\d{6,}(?:/|\?h=)[0-9a-f]{8,}",
        "unlisted video link",
    ),
    (r"\b(?:drive|docs)\.google\.com/\S*/d/[A-Za-z0-9_-]{20,}", "shared document link"),
    (r"\bclaude\.ai/(?:code/session_|share/)[\w-]+", "assistant session link"),
]
SCISSORS = "# ------------------------ >8 ------------------------"
NAME_RULE = "private skill, agent or command name"


class CannotRun(Exception):
    """The check could not do its job, so the commit or push must not go ahead."""


def git(*args: str) -> str:
    done = subprocess.run(["git", *args], capture_output=True)
    if done.returncode:
        detail = done.stderr.decode(errors="replace").strip()
        raise CannotRun(f"git {args[0]} failed: {detail}")
    return done.stdout.decode("utf-8", errors="replace")


def published_names() -> set[str]:
    """Skill, agent, command and plugin names that this repository publishes itself."""
    names = set()
    for path in git("ls-files", "claude-code", "gemini-gems").splitlines():
        parts = Path(path).parts
        if parts[0] == "gemini-gems":
            names.add(Path(parts[1]).stem.lower())
        elif len(parts) > 2:
            names.add(Path(parts[2]).stem.lower())
    return names


def names_in(folder: Path) -> set[str]:
    return {
        (entry.name if entry.is_dir() else entry.stem).lower()
        for entry in folder.iterdir()
        if not entry.name.startswith((".", "_"))
    }


def name_rules(names: set[str]) -> list[tuple[re.Pattern, str]]:
    """Plain names only count as a /command, a path or in backticks; hyphenated ones always do."""

    def either(options):
        return "|".join(map(re.escape, sorted(options, key=len, reverse=True)))

    rules = []
    if names:
        before = r"(?:(?<![\w./:-])/|\b(?:skills|agents|commands)/)"
        rules.append(rf"{before}(?:{either(names)})(?![\w-])|`(?:{either(names)})`")
    hyphenated = [name for name in names if "-" in name]
    if hyphenated:
        rules.append(rf"(?<![\w-])(?:{either(hyphenated)})(?![\w-])")
    return [(re.compile(rule, re.I), NAME_RULE) for rule in rules]


def load_rules(paths: list[str], published: set[str]) -> list[tuple[re.Pattern, str]]:
    rules = [(re.compile(pattern, re.I), label) for pattern, label in GENERIC]
    names, allowed = set(), set(published)
    for raw in paths:
        source = Path(raw).expanduser()
        if not source.is_file():
            raise CannotRun("a private word list set in publiccheck.terms is missing")
        for number, line in enumerate(source.read_text(encoding="utf-8").splitlines(), 1):
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if line.startswith("@names-in "):
                folder = Path(line.split(None, 1)[1]).expanduser()
                if not folder.is_dir():
                    raise CannotRun(f"private word list line {number}: the folder is missing")
                names |= names_in(folder)
            elif line.startswith("@allow "):
                allowed.add(line.split(None, 1)[1].lower())
            else:
                try:
                    pattern = re.compile(line, re.I)
                except re.error as error:
                    raise CannotRun(f"private word list line {number}: {error}") from error
                rules.append((pattern, f"private word ({source.stem}, line {number})"))
    return rules + name_rules(names - allowed)


def labels(line: str, rules) -> list[str]:
    return list(dict.fromkeys(label for pattern, label in rules if pattern.search(line)))


def scan(where: str, text: str, rules) -> list[str]:
    return [
        f"{where}:{number}: {label}"
        for number, line in enumerate(text.splitlines(), 1)
        for label in labels(line, rules)
    ]


def scan_files(rules, staged: bool) -> list[str]:
    found = []
    for path in filter(None, git("ls-files", "-z").split("\0")):
        found += [f"{path}: {label} in the file name" for label in labels(path, rules)]
        if staged:
            text = git("show", f":{path}")
        elif Path(path).is_file():
            text = Path(path).read_text(encoding="utf-8", errors="replace")
        else:
            continue
        if "\0" not in text:
            found += scan(path, text, rules)
    return found


def outgoing(line: str) -> list[str]:
    """Commits that one pre-push line would publish."""
    _, new, _, old = line.split()
    if not new.strip("0"):
        return []
    known = subprocess.run(["git", "cat-file", "-e", f"{old}^{{commit}}"], capture_output=True)
    span = [f"{old}..{new}"] if known.returncode == 0 else [new]
    return git("rev-list", *span).split()


def scan_commits(rules, refs: str) -> list[str]:
    """Check the message, author and every added line of each outgoing commit."""
    found, commits = [], {}
    for line in refs.splitlines():
        if line.strip():
            found += [f"{label} in a branch or tag name" for label in labels(line.split()[2], rules)]
            commits.update(dict.fromkeys(outgoing(line)))
    for commit in commits:
        short = f"commit {commit[:9]}"
        about = git("show", "-s", "--format=%an <%ae>%n%cn <%ce>%n%B", commit)
        found += scan(f"{short} message", about, rules)
        path = "?"
        changes = git("show", "-m", "--first-parent", "--format=", "--unified=0", "--no-color", commit)
        for change in changes.splitlines():
            if change.startswith("+++ "):
                path = change[6:]
            if change.startswith("+"):
                found += [f"{short} {path}: {label}" for label in labels(change[1:], rules)]
    return list(dict.fromkeys(found))


def run(argv: list[str]) -> list[str]:
    if len(argv) == 2:
        argv = [argv[0], str(Path(argv[1]).resolve())]
    os.chdir(git("rev-parse", "--show-toplevel").strip())
    listed = subprocess.run(
        ["git", "config", "--get-all", "publiccheck.terms"], capture_output=True, text=True
    )
    paths = [path for path in listed.stdout.splitlines() if path]
    if not paths:
        print("public check: no private word list set, using the built-in rules only", file=sys.stderr)
    rules = load_rules(paths, published_names())
    if argv == []:
        return scan_files(rules, staged=False)
    if argv == ["--staged"]:
        return scan_files(rules, staged=True)
    if argv == ["--pre-push"]:
        return scan_commits(rules, sys.stdin.read())
    if len(argv) == 2 and argv[0] == "--message":
        text = Path(argv[1]).read_text(encoding="utf-8", errors="replace")
        return scan("commit message", text.split(SCISSORS)[0], rules)
    raise CannotRun("unknown argument; see the top of this file")


def main(argv: list[str]) -> int:
    try:
        found = run(argv)
    except (CannotRun, OSError, ValueError) as error:
        print(f"public check could not run: {error}", file=sys.stderr)
        return 2
    for item in found:
        print(item, file=sys.stderr)
    if found:
        print(
            f"public check: {len(found)} finding(s). "
            "Remove the private detail or use a neutral example.",
            file=sys.stderr,
        )
        return 1
    print("public check passed")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
