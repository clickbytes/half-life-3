"""Every check of the validator, seen to fail.

A check that has not been seen to fail is not a check. Each case below copies
the repository, breaks one input, runs the validator on the copy and requires
it to fail with the name of the check and of the file. One more test requires
that every check in tools/check.py has a case here, so a rule cannot be added
without its failure.

A case breaks the rule, not a fact about the data: each one writes the record
it needs, so it keeps testing when the records of the project change.
"""

import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import check  # noqa: E402

CLAIM = """---
id: C-9001
kind: claim
title: "A claim written by the test"
type: computation
status: computed
novelty: unknown
statement_check: not compared
introduced: 0.1.0
sources: []
assumes: []
evidence: [tools/check.py]
proof:
---

## Statement

A statement.

## Evidence

## Alternative explanation

## What would end it

A counterexample.

## Against the source
"""

QUESTION = """---
id: Q-9001
kind: question
title: "A question written by the test"
status: open
needs: [data]
blocks: []
blocked_by: []
answered_by: []
introduced: 0.1.0
---

## The question

A question.

## What would close it

An answer.

## Where it stands
"""


def read(root, rel):
    with open(os.path.join(root, rel), encoding="utf-8") as f:
        return f.read()


def write(root, rel, text):
    with open(os.path.join(root, rel), "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def add(root, rel, text, ident):
    write(root, rel, text)
    write(root, "IDS.txt", read(root, "IDS.txt") + ident + "\n")


def sub(root, rel, old, new):
    text = read(root, rel)
    assert old in text, "%s does not hold %r: the case no longer breaks anything" % (rel, old)
    write(root, rel, text.replace(old, new, 1))


def claim(root, old=None, new=None):
    text = CLAIM if old is None else CLAIM.replace(old, new)
    assert old is None or text != CLAIM
    add(root, "claims/C-9001.md", text, "C-9001")


# check name -> (function that breaks a copy, file the message must name)
CASES = {
    "frontmatter": (lambda r: claim(r, "kind: claim", "kind: question"), "claims/C-9001.md"),
    "fields": (lambda r: claim(r, "novelty: unknown", "novelty: surprising"), "claims/C-9001.md"),
    "sections": (lambda r: claim(r, "A counterexample.\n", ""), "claims/C-9001.md"),
    "ledger": (lambda r: write(r, "claims/C-9001.md", CLAIM), "claims/C-9001.md"),
    "links": (lambda r: claim(r, "assumes: []", "assumes: [C-9999]"), "claims/C-9001.md"),
    "status": (lambda r: claim(r, "evidence: [tools/check.py]", "evidence: []"), "claims/C-9001.md"),
    "evidence": (lambda r: claim(r, "tools/check.py", "tools/check.py::no_such_function"), "claims/C-9001.md"),
    "sources": (lambda r: claim(r, "statement_check: not compared", "statement_check: found"), "claims/C-9001.md"),
    "ids": (lambda r: write(r, "HYPOTHESIS.md", read(r, "HYPOTHESIS.md") + "\nSee T-9999.\n"), "HYPOTHESIS.md"),
    "version": (lambda r: sub(r, "HYPOTHESIS.md", "**Version:** ", "**Version:** 9."), "HYPOTHESIS.md"),
    "changelog": (lambda r: sub(r, "CHANGELOG.md", "## Unreleased", "## Unreleased\n\n- An entry with no direction."),
                  "CHANGELOG.md"),
    "manuscript": (lambda r: write(r, "manuscript/99-stray.md", "## A section nobody listed\n"),
                   "manuscript/99-stray.md"),
    "generated": (lambda r: write(r, "TODO.md", read(r, "TODO.md") + "\n- a line typed by hand\n"), "TODO.md"),
}

# Rules inside a check that the table above does not reach, each seen to fail too.
MORE = [
    ("ledger", lambda r: write(r, "IDS.txt", read(r, "IDS.txt") + "T-9001\n"), "IDS.txt"),
    ("links", lambda r: (add(r, "questions/Q-9001.md", QUESTION.replace("blocks: []", "blocks: [Q-9002]"), "Q-9001"),
                         add(r, "questions/Q-9002.md", QUESTION.replace("Q-9001", "Q-9002"), "Q-9002")),
     "questions/Q-9001.md"),
    ("status", lambda r: add(r, "questions/Q-9001.md", QUESTION.replace("status: open", "status: answered"), "Q-9001"),
     "questions/Q-9001.md"),
    ("status", lambda r: claim(r, "status: computed", "status: derived"), "claims/C-9001.md"),
    ("fields", lambda r: add(r, "questions/Q-9001.md", QUESTION.replace("needs: [data]", "needs: [luck]"), "Q-9001"),
     "questions/Q-9001.md"),
    ("manuscript", lambda r: write(r, "tools/readme-template.md",
                                   read(r, "tools/readme-template.md") + "\n<!-- table: clues -->\n"),
     "tools/readme-template.md"),
    ("evidence", lambda r: claim(r, "proof:", "proof: proofs/C-9001.md"), "claims/C-9001.md"),
]


class Validator(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.mkdtemp(prefix="check-test-")
        cls.clean = os.path.join(cls.tmp, "_base")
        shutil.copytree(ROOT, cls.clean, ignore=shutil.ignore_patterns(".git", "__pycache__", ".pytest_cache", ".venv"))

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.tmp, ignore_errors=True)

    def run_on(self, breaker, label):
        copy = os.path.join(self.tmp, re.sub(r"\W", "-", label))
        shutil.copytree(self.clean, copy)
        if breaker:
            breaker(copy)
        r = subprocess.run([sys.executable, os.path.join(copy, "tools", "check.py")],
                           cwd=copy, capture_output=True, text=True)
        shutil.rmtree(copy, ignore_errors=True)
        return r

    def test_the_repository_as_it_stands_passes(self):
        r = self.run_on(None, "clean")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def test_an_added_record_that_breaks_nothing_passes_validation(self):
        # The control for every case built on CLAIM: unbroken, it trips only the generated files.
        r = self.run_on(lambda root: claim(root), "control")
        other = [line for line in r.stdout.split("\n") if line.startswith("[") and not line.startswith("[generated]")]
        self.assertEqual(other, [], r.stdout)

    def test_every_check_has_a_case(self):
        self.assertEqual(sorted(CASES), sorted(name for name, _ in check.CHECKS))

    def test_every_check_is_seen_to_fail(self):
        cases = [(name, breaker, where) for name, (breaker, where) in CASES.items()] + MORE
        for n, (name, breaker, where) in enumerate(cases):
            with self.subTest(check=name, file=where):
                r = self.run_on(breaker, "%s-%d" % (name, n))
                self.assertNotEqual(r.returncode, 0, "the '%s' check let a broken input through" % name)
                hits = [line for line in r.stdout.split("\n") if line.startswith("[%s] %s:" % (name, where))]
                self.assertTrue(hits, "no message from '%s' naming %s:\n%s" % (name, where, r.stdout))


if __name__ == "__main__":
    unittest.main()
