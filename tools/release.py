#!/usr/bin/env python3
"""Closing a version, and deciding whether a push to the main branch is a release.

    python tools/release.py X.Y.Z       close the version on `next`: every file that states it, and the changelog
    python tools/release.py --decide    for the pipeline: prints `release vX.Y.Z`, `nothing` or `refuse`
    python tools/release.py --notes     the newest released section of the changelog, as release notes
    python tools/release.py --self-test

A version number means a change to what a reader is given. So:

- a version with no tag yet is a release, and the pipeline sets the tag: nobody pushes one by hand;
- a push that leaves the reader's files as they were at the tag releases nothing (tooling takes no number);
- a push that changes them under a number already tagged is refused.

Standard library only; `--decide` asks git.
"""

import datetime
import os
import re
import shutil
import subprocess
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import records as R  # noqa: E402

# What a reader is given: the formulation, the manuscript and every record that shows in it.
# Tasks are in no part of the paper, and neither are tools.
READER = ["HYPOTHESIS.md", "manuscript", "claims", "questions", "decisions", "sources", "iterations"]


def _git(root, *args):
    return subprocess.run(["git", "-c", "user.name=release", "-c", "user.email=release@example.invalid"] + list(args),
                          cwd=root, capture_output=True, text=True)


def _version_of(root):
    m = re.search(r'^version\s*=\s*"([^"]+)"', R.read_text(os.path.join(root, "pyproject.toml")), re.M)
    return m.group(1) if m else ""


def decide(root):
    tag = "v" + _version_of(root)
    if tag not in _git(root, "tag", "--list").stdout.split():
        return "release " + tag
    present = [p for p in READER if os.path.exists(os.path.join(root, p))]
    changed = _git(root, "diff", "--quiet", tag, "HEAD", "--", *present).returncode != 0
    return "refuse" if changed else "nothing"


def notes():
    for heading, entries in R.changelog():
        if heading != "Unreleased":
            return "\n".join("- " + e for e in entries)
    return ""


def _key(v):
    return tuple(int(x) for x in v.split("."))


def bump(new, today=None):
    old = R.version()
    if not R.VERSION_RE.match(new) or _key(new) <= _key(old):
        sys.exit("the new version must be X.Y.Z and greater than %s" % old)
    log = R.read_text(R.path("CHANGELOG.md"))
    m = re.search(r"^## Unreleased[ \t]*\n(.*?)(?=^## )", log, re.S | re.M)
    if not m or not re.search(r"^- ", m.group(1), re.M):
        sys.exit("'## Unreleased' in CHANGELOG.md holds no entry: a version says what changed and which way it cut")
    today = today or datetime.date.today().isoformat()
    log = log.replace("## Unreleased", "## Unreleased\n\n## %s (%s)" % (new, today), 1)
    R.write_text(R.path("CHANGELOG.md"), log)
    swaps = [
        ("pyproject.toml", r'^version\s*=\s*"[^"]+"', 'version = "%s"' % new),
        ("HYPOTHESIS.md", r"^\*\*Version:\*\* \S+", "**Version:** %s" % new),
        ("CITATION.cff", r'^version:.*$', 'version: "%s"' % new),
        ("CITATION.cff", r'^date-released:.*$', 'date-released: "%s"' % today),
    ]
    for rel, pattern, line in swaps:
        text = R.read_text(R.path(rel))
        R.write_text(R.path(rel), re.sub(pattern, lambda _m: line, text, count=1, flags=re.M))
    import generate
    generate.write()
    print("version %s closed. Review the diff, run `python build.py --test`, commit, and open the pull request "
          "from `next` to the main branch: its merge is the release." % new)


def self_test():
    """decide() on a scratch repository, through the three answers; bump() on a copy of this one."""
    tmp = tempfile.mkdtemp(prefix="release-test-")
    try:
        repo = os.path.join(tmp, "scratch")
        os.makedirs(os.path.join(repo, "tools"))
        R.write_text(os.path.join(repo, "pyproject.toml"), 'version = "0.1.0"\n')
        R.write_text(os.path.join(repo, "HYPOTHESIS.md"), "first\n")
        R.write_text(os.path.join(repo, "tools", "x.py"), "pass\n")
        _git(repo, "init", "-q")
        _git(repo, "add", "-A")
        _git(repo, "commit", "-q", "-m", "one")
        assert decide(repo) == "release v0.1.0", decide(repo)
        _git(repo, "tag", "v0.1.0")
        assert decide(repo) == "nothing", decide(repo)
        R.write_text(os.path.join(repo, "tools", "x.py"), "print(1)\n")
        _git(repo, "commit", "-q", "-am", "tooling")
        assert decide(repo) == "nothing", "tooling takes no version number"
        R.write_text(os.path.join(repo, "HYPOTHESIS.md"), "second\n")
        _git(repo, "commit", "-q", "-am", "formulation")
        assert decide(repo) == "refuse", "a reader's file changed under a number already tagged"
        R.write_text(os.path.join(repo, "pyproject.toml"), 'version = "0.2.0"\n')
        _git(repo, "commit", "-q", "-am", "version")
        assert decide(repo) == "release v0.2.0", decide(repo)

        copy = os.path.join(tmp, "copy")
        shutil.copytree(R.ROOT, copy, ignore=shutil.ignore_patterns(".git", "__pycache__", ".pytest_cache"))
        log = os.path.join(copy, "CHANGELOG.md")
        run = lambda *a: subprocess.run([sys.executable] + list(a), cwd=copy, capture_output=True, text=True)
        empty = run("tools/release.py", "9.0.0")
        assert empty.returncode != 0, "a version with nothing under Unreleased was closed"
        R.write_text(log, R.read_text(log).replace("## Unreleased", "## Unreleased\n\n- [neutral] A change made by the self-test.", 1))
        done = run("tools/release.py", "9.0.0")
        assert done.returncode == 0, done.stdout + done.stderr
        ok = run("tools/check.py")
        assert ok.returncode == 0, "after closing a version the validator refuses the repository:\n" + ok.stdout
        back = run("tools/release.py", "0.0.1")
        assert back.returncode != 0, "a version number went backwards"
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    print("release: self-test passed")
    return 0


def main(argv):
    if argv == ["--decide"]:
        answer = decide(R.ROOT)
        print(answer)
        if answer == "refuse":
            sys.stderr.write("refused: a file among %s changed under version %s, which is already tagged. A change to what a "
                             "reader is given needs a new version: python tools/release.py X.Y.Z on `next`.\n"
                             % (", ".join(READER), R.version()))
        return 1 if answer == "refuse" else 0
    if argv == ["--notes"]:
        print(notes())
        return 0
    if argv == ["--self-test"]:
        return self_test()
    if len(argv) == 1 and R.VERSION_RE.match(argv[0]):
        bump(argv[0])
        return 0
    print(__doc__)
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
