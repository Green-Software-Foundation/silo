#!/usr/bin/env python3
"""Mechanical checks for an Assembly Topic, per TOPIC-STANDARD.md.

Usage: python3 assembly/tools/lint_topic.py assembly/topics/<n>

Checks the rules a script can check (R17, R20, R22 and template word limits).
Judgement rules still need a human or independent review.
"""
import re
import sys
from pathlib import Path

UK_WORDS = {
    "normalise", "normalised", "normalisation", "standardise", "standardised",
    "standardisation", "organise", "organised", "organisation", "organisations",
    "prioritise", "prioritised", "optimise", "optimised", "optimisation",
    "recognise", "recognised", "summarise", "summarised", "authorise", "authorised",
    "serialise", "serialisation", "minimise", "maximise", "utilisation", "realise",
    "centre", "behaviour", "favour", "labelled", "modelled", "programme", "colour",
}

errors = []


def err(path, line_no, msg):
    errors.append(f"{path}:{line_no}: {msg}")


def check_style(path, text):
    for i, line in enumerate(text.splitlines(), 1):
        if "—" in line:
            err(path, i, "R22 em dash")
        for word in re.findall(r"[A-Za-z]+", line):
            if word.lower() in UK_WORDS:
                err(path, i, f"R22 UK spelling: {word}")


def discover_questions(text):
    """Return (line_no, bold_line) for each numbered Discover question."""
    out = []
    for i, line in enumerate(text.splitlines(), 1):
        if re.match(r"^\*\*\d+ .*\*\*\s*$", line.strip()):
            out.append((i, line.strip()))
    return out


def check_definition(path, text):
    section = re.search(r"#+ Discover questions\n(.*?)(\n#+ |\Z)", text, re.S)
    if not section:
        err(path, 0, "no Discover questions section")
        return []
    offset = text[: section.start(1)].count("\n")
    qs = [(n + offset, q) for n, q in discover_questions(section.group(1))]
    if len(qs) > 4:
        err(path, qs[0][0], f"R20 {len(qs)} Discover questions, maximum 4")
    for n, q in qs:
        if q.count("?") != 1:
            err(path, n, "R17 bold question must contain exactly one question mark")
        if re.search(r"\?.*\b(and|or)\b.*\?", q) or re.search(r",\s*and how\b", q):
            err(path, n, "R17 bold line looks like two questions")
    for i, line in enumerate(text.splitlines(), 1):
        m = re.match(r"^\*\*D(\d+(\.\d+)?)\b", line.strip())
        if m and m.group(2):
            err(path, i, "R22 decision numbered D<topic>.<n>; use D<n> within the Topic")
    return [q for _, q in qs]


def check_template(path, text):
    for i, line in enumerate(text.splitlines(), 1):
        if line.startswith("| **D") and "Up to" not in line:
            err(path, i, "R14 table row has no word limit")
    if "pairs answers" not in text:
        err(path, 0, "R15 Where This Came From lacks the pairing sentence")


def main(topic_dir):
    d = Path(topic_dir)
    defs = list(d.glob("topic-*-definition.md"))
    temps = list(d.glob("topic-*-candidate-template.md"))
    qfile = d / "discover" / "r1" / "discover-r1-questions.md"
    if not defs:
        sys.exit(f"no topic-*-definition.md in {d}")
    def_qs = []
    for p in defs:
        t = p.read_text()
        check_style(p, t)
        def_qs = check_definition(p, t)
    for p in temps:
        t = p.read_text()
        check_style(p, t)
        check_template(p, t)
    if not temps:
        err(d, 0, "no candidate template")
    if qfile.exists():
        t = qfile.read_text()
        check_style(qfile, t)
        file_qs = [q for _, q in discover_questions(t)]
        if file_qs != def_qs:
            err(qfile, 0, "Discover questions differ from the definition's Discover section")
    for e in errors:
        print(e)
    print(f"{len(errors)} error(s)")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
