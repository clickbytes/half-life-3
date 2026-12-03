#!/usr/bin/env python3
"""Everything that is generated from the records. Standard library only.

    python tools/generate.py     write every generated file

`outputs()` returns {relative path: text} and writes nothing, so the validator
can compare what is on disk with what the sources produce. Nothing here prints a
date or a time: a generated file changes only when a source changes.

A marker is a line of its own, never a string inside a sentence:

    <!-- version -->            the version line
    <!-- status -->             the state of the records, in counts
    <!-- latest -->             the newest released section of the changelog
    <!-- table: claims -->      every claim with its status
    <!-- table: questions -->   the questions that are not settled
    <!-- table: decisions -->   the decisions in force
"""

import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import records as R  # noqa: E402

NOTE = R.GENERATED_NOTE
AWAY = ["access", "laboratory", "field", "author", "person"]


def _by_kind():
    return {kind: [r for r in R.load(kind) if r["fields"] is not None] for kind in R.KINDS}


def _link(rec, base):
    return "[%s](%s%s)" % (rec["id"], base, rec["path"])


def _plain(text, limit=0):
    """A record's words quoted into another file: one line, and links reduced to
    their text, because a relative link is only right in the file it was written in."""
    return R.one_line(re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", text or ""), limit)


def _cell(text):
    return _plain(text).replace("|", "\\|")


def _counts(recs, key):
    counts = {}
    for r in recs:
        counts[r["fields"].get(key, "")] = counts.get(r["fields"].get(key, ""), 0) + 1
    return counts


def _spell(counts, order):
    parts = ["%d %s" % (counts[k], k) for k in order if counts.get(k)]
    return ", ".join(parts) if parts else "none"


def directions():
    counts = dict.fromkeys(R.DIRECTIONS, 0)
    for heading, entries in R.changelog():
        for e in entries:
            m = re.match(r"^\[(\w+)\]", e)
            if m and m.group(1) in counts:
                counts[m.group(1)] += 1
    return counts


def version_line():
    return "**Version %s** · a research programme, unpublished and not peer reviewed" % R.version()


def status_rows(k):
    claims, questions, decisions, tasks, iterations = (
        k["claim"], k["question"], k["decision"], k["task"], k["iteration"])
    unsettled = [q for q in questions if q["fields"].get("status") in ("proposed", "open")]
    open_tasks = [t for t in tasks if t["fields"].get("status") == "open"]
    away = [t for t in open_tasks
            if t["fields"].get("sort") == "decide" or set(R.aslist(t, "needs")) & set(AWAY)]
    d = directions()
    rows = [
        ("Claims", "%d: %s" % (len(claims), _spell(_counts(claims, "status"), R.KINDS["claim"]["enums"]["status"]))),
        ("Questions", "%d open or proposed, of %d" % (len(unsettled), len(questions))),
        ("Decisions", "%d in force, %d superseded" % (
            len([x for x in decisions if x["fields"].get("status") == "accepted"]),
            len([x for x in decisions if x["fields"].get("status") == "superseded"]))),
        ("Iterations", "%d: %s" % (len(iterations), _spell(_counts(iterations, "status"),
                                                       R.KINDS["iteration"]["enums"]["status"]))),
        ("Sources", "%d: %s" % (len(k["source"]), _spell(_counts(k["source"], "reading_level"),
                                                    R.KINDS["source"]["enums"]["reading_level"]))),
        ("Open tasks", "%d, of which %d wait for a decision or for someone outside" % (len(open_tasks), len(away))),
        ("Changes, by the way each cut", "%d against, %d for, %d neutral" % (d["against"], d["for"], d["neutral"])),
    ]
    return rows


def status_block(k):
    out = ["| | |", "| --- | --- |"]
    out += ["| %s | %s |" % row for row in status_rows(k)]
    return "\n".join(out)


def latest_block():
    for heading, entries in R.changelog():
        if heading != "Unreleased":
            return "\n".join(["**%s**" % heading, ""] + ["- " + e for e in entries])
    return "Nothing released yet."


def table_claims(k, base):
    out = ["| Id | Claim | Type | Status | Novelty | Against its source |", "| --- | --- | --- | --- | --- | --- |"]
    for r in k["claim"]:
        f = r["fields"]
        out.append("| %s | %s | %s | %s | %s | %s |" % (
            _link(r, base), _cell(f.get("title", "")), f.get("type", ""), f.get("status", ""),
            f.get("novelty", ""), f.get("statement_check", "")))
    if len(out) == 2:
        out.append("| | No claim is recorded yet. | | | | |")
    return "\n".join(out)


def table_questions(k, base):
    out = ["| Id | Question | Status | Needs | What would close it |", "| --- | --- | --- | --- | --- |"]
    for r in k["question"]:
        f = r["fields"]
        if f.get("status") in ("proposed", "open"):
            out.append("| %s | %s | %s | %s | %s |" % (
                _link(r, base), _cell(f.get("title", "")), f.get("status", ""),
                ", ".join(R.aslist(r, "needs")), _cell(_plain(R.section(r["body"], "What would close it"), 220))))
    if len(out) == 2:
        out.append("| | No question is open. | | | |")
    return "\n".join(out)


def table_decisions(k, base):
    out = ["| Id | Decision | Date |", "| --- | --- | --- |"]
    for r in k["decision"]:
        f = r["fields"]
        if f.get("status") == "accepted":
            out.append("| %s | %s | %s |" % (_link(r, base), _cell(f.get("title", "")), f.get("date", "")))
    if len(out) == 2:
        out.append("| | No decision is recorded yet. | |")
    return "\n".join(out)


def render(text, k, base=""):
    """Replace every marker line of a text by what it stands for."""
    def swap(m):
        name = m.group(1)
        if name == "version":
            return version_line()
        if name == "status":
            return status_block(k)
        if name == "latest":
            return latest_block()
        if name == "table: claims":
            return table_claims(k, base)
        if name == "table: questions":
            return table_questions(k, base)
        if name == "table: decisions":
            return table_decisions(k, base)
        raise ValueError("unknown marker '%s'" % name)
    return re.sub(r"^<!-- (version|status|latest|table: .*?) -->[ \t]*$", swap, text, flags=re.M)


def readme(k):
    return NOTE.replace("the records", "tools/readme-template.md and the records") + "\n" + render(
        R.read_text(R.path("tools", "readme-template.md")), k)


def paper(k):
    order = [x.strip() for x in R.read_text(R.path("manuscript", "ORDER.txt")).split("\n")
             if x.strip() and not x.startswith("#")]
    parts = [render(R.read_text(R.path("manuscript", name)).strip(), k, base="../") for name in order]
    return NOTE + "\n\n" + "\n\n".join(parts) + "\n"


def todo(k):
    tasks = k["task"]
    open_tasks = [t for t in tasks if t["fields"].get("status") == "open"]
    out = [NOTE, "", "# Outstanding work", "",
           "Generated from the task records in `tasks/`. A task is made with `python research.py new task "
           "\"TITLE\"` and closed with `python research.py set T-NNNN status done`, with a line in its file "
           "saying by what. A task is never deleted.", ""]
    groups = [
        ("Needs a decision", [t for t in open_tasks if t["fields"].get("sort") == "decide"]),
        ("Work the project can do unaided", [t for t in open_tasks if t["fields"].get("sort") == "work"
                                             and not set(R.aslist(t, "needs")) & set(AWAY)]),
        ("Work that needs someone or something outside", [t for t in open_tasks if t["fields"].get("sort") == "work"
                                                          and set(R.aslist(t, "needs")) & set(AWAY)]),
        ("Blocked", [t for t in open_tasks if t["fields"].get("sort") == "blocked"]),
    ]
    for title, group in groups:
        out += ["## %s" % title, ""]
        if not group:
            out += ["Nothing.", ""]
            continue
        for t in group:
            out.append("- %s · %s · needs %s · raised in %s" % (
                _link(t, ""), R.one_line(t["fields"].get("title", "")),
                ", ".join(R.aslist(t, "needs")), t["fields"].get("raised", "")))
        out.append("")
    closed = _counts([t for t in tasks if t["fields"].get("status") != "open"], "status")
    out += ["## Closed", "", "%s." % _spell(closed, ["done", "dropped", "superseded"]).capitalize(), ""]
    return "\n".join(out)


def open_questions(k):
    out = [NOTE, "", "# Open questions", "",
           "Generated from the question records in `questions/`: where the thinking forks, what would close "
           "each fork, and what it needs.", ""]
    unsettled = [q for q in k["question"] if q["fields"].get("status") in ("proposed", "open")]
    if not unsettled:
        out += ["No question is open.", ""]
    for q in unsettled:
        f = q["fields"]
        out += ["## %s · %s" % (q["id"], R.one_line(f.get("title", ""))), "",
                "**Status:** %s · **Needs:** %s · [record](%s)" % (
                    f.get("status", ""), ", ".join(R.aslist(q, "needs")), q["path"]), ""]
        if R.aslist(q, "blocked_by"):
            out += ["**Blocked by:** %s" % ", ".join(R.aslist(q, "blocked_by")), ""]
        if R.aslist(q, "blocks"):
            out += ["**Blocks:** %s" % ", ".join(R.aslist(q, "blocks")), ""]
        out += ["**What would close it.** %s" % _plain(R.section(q["body"], "What would close it")), ""]
    settled = [q for q in k["question"] if q["fields"].get("status") in ("answered", "closed")]
    out += ["## Settled", ""]
    if not settled:
        out += ["None yet.", ""]
    for q in settled:
        by = ", ".join(R.aslist(q, "answered_by"))
        out.append("- %s · %s · %s%s" % (_link(q, ""), R.one_line(q["fields"].get("title", "")),
                                        q["fields"].get("status", ""), (" by " + by) if by else ""))
    if settled:
        out.append("")
    return "\n".join(out)


def claims_index(k):
    return "\n".join([NOTE, "", "# Claims", "",
                      "One file per claim. A claim changes status, never statement; a wrong claim stays, "
                      "as `refuted` or `withdrawn`.", "", table_claims(k, "../"), ""])


def brief(k):
    """The state of the project as one page to hand to a reviewer or an agent. It leads with what was overturned."""
    base = "../"
    out = [NOTE, "", "# Brief", "", version_line(), "",
           "The state of the project in computed numbers, for a reviewer or an agent that starts cold. "
           "Nothing here is typed by hand.", "", status_block(k), "", "## What has been overturned", ""]
    fallen = ["- %s · %s · %s" % (_link(c, base), c["fields"].get("status"), R.one_line(c["fields"].get("title", "")))
              for c in k["claim"] if c["fields"].get("status") in ("refuted", "withdrawn")]
    fallen += ["- %s · superseded by %s · %s" % (_link(d, base), d["fields"].get("superseded_by", ""),
                                               R.one_line(d["fields"].get("title", "")))
               for d in k["decision"] if d["fields"].get("status") == "superseded"]
    out += fallen or ["Nothing yet."]
    out += ["", "## What stands", ""]
    standing = [c for c in k["claim"] if c["fields"].get("status") not in ("refuted", "withdrawn")]
    out += ["- %s · %s, %s · %s" % (_link(c, base), c["fields"].get("type"), c["fields"].get("status"),
                                   _plain(R.section(c["body"], "Statement"), 260)) for c in standing] or ["Nothing yet."]
    out += ["", "## Open questions", "", table_questions(k, base), "", "## Iterations under way", ""]
    running = ["- %s · %s · %s · on %s" % (_link(i, base), i["fields"].get("status"),
                                          R.one_line(i["fields"].get("title", "")), i["fields"].get("question", ""))
               for i in k["iteration"] if i["fields"].get("status") in ("planned", "running")]
    out += running or ["None."]
    out += ["", "## What waits for a decision or for someone outside", ""]
    waiting = ["- %s · %s · needs %s · %s" % (_link(t, base), t["fields"].get("sort"),
                                             ", ".join(R.aslist(t, "needs")), R.one_line(t["fields"].get("title", "")))
               for t in k["task"] if t["fields"].get("status") == "open"
               and (t["fields"].get("sort") == "decide" or set(R.aslist(t, "needs")) & set(AWAY))]
    out += waiting or ["Nothing."]
    out += ["", "## Latest released changes", "", latest_block(), ""]
    return "\n".join(out)


def outputs():
    k = _by_kind()
    return {
        "README.md": readme(k),
        "TODO.md": todo(k),
        "OPEN_QUESTIONS.md": open_questions(k),
        "claims/README.md": claims_index(k),
        "build/paper.md": paper(k),
        "build/BRIEF.md": brief(k),
    }


def write():
    changed = []
    for rel, text in sorted(outputs().items()):
        p = R.path(rel)
        if not os.path.isfile(p) or R.read_text(p).replace("\r\n", "\n") != text:
            R.write_text(p, text)
            changed.append(rel)
    return changed


if __name__ == "__main__":
    for name in write():
        print("wrote %s" % name)
