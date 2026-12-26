#!/usr/bin/env python3
"""Fail when a pull request description does not answer the template.

The questions come from PULL_REQUEST_TEMPLATE.md, so editing the template updates this check.
The description is untrusted: it is only compared with the template, and never printed.
"""
import json
import os
import re
import sys
from pathlib import Path

TEMPLATE = Path(__file__).resolve().parent.parent / "PULL_REQUEST_TEMPLATE.md"
RULES = "https://github.com/kishorkukreja/awesome-supply-chain/blob/main/"

FIELD = re.compile(r"^\s*[-*]\s+\*\*(.+?)\*\*\s*(.*)$")
BOX = re.compile(r"^\s*[-*]\s+\[([ xX])\]\s*(.*)$")
HEADING = re.compile(r"^#{1,6}\s+(.*)$")


def key(text):
    """Compare questions by their words, so that spacing, links and punctuation do not matter."""
    text = re.sub(r"\]\([^)]*\)", "]", text)
    return " ".join(re.findall(r"\w+", text.lower()))


def parse(text):
    """Split a description into free text by heading, answers by question, and checkboxes."""
    text = re.sub(r"<!--.*?(?:-->|\Z)", "", text.replace("\r\n", "\n"), flags=re.DOTALL)
    prose, fields, boxes = {}, {}, {}
    heading, field = None, None
    for line in text.split("\n"):
        if match := HEADING.match(line):
            heading, field = match.group(1).strip(), None
            prose.setdefault(heading, "")
        elif match := BOX.match(line):
            boxes[match.group(2).strip()] = match.group(1) != " "
            field = None
        elif match := FIELD.match(line):
            field = match.group(1)
            fields[field] = {"answer": match.group(2), "heading": heading}
        elif field:
            fields[field]["answer"] += "\n" + line
        elif heading:
            prose[heading] += line + "\n"
    return prose, fields, boxes


def missing_answers(template, description):
    """The template's own wording for everything the description leaves out."""
    asked_prose, asked_fields, asked_boxes = parse(template)
    prose, fields, boxes = parse(description)
    prose = {key(k): v for k, v in prose.items()}
    fields = {key(k): v["answer"] for k, v in fields.items()}
    boxes = {key(k): v for k, v in boxes.items()}

    def answered(question):
        # The template's hint, such as "(author, employee, user, none):", is not an answer.
        hint = asked_fields[question]["answer"].strip()
        answer = fields.get(key(question), "").strip()
        return bool(re.search(r"\w", answer.removeprefix(hint)))

    sections = {}
    for question, field in asked_fields.items():
        sections.setdefault(field["heading"], []).append(question)

    missing = []
    for heading in asked_prose:
        is_question = heading.endswith("?")
        if is_question and not re.search(r"\w", prose.get(key(heading), "")):
            missing.append(heading)

    # One of the "If you are" sections has to be complete. Report on the one they got furthest with.
    unanswered = {h: [q for q in qs if not answered(q)] for h, qs in sections.items()}
    if all(unanswered.values()):
        if all(len(unanswered[h]) == len(sections[h]) for h in sections):
            missing.append("One of these sections: " + " / ".join(f'"{h}"' for h in sections))
        else:
            missing += unanswered[max(sections, key=lambda h: 1 - len(unanswered[h]) / len(sections[h]))]

    missing += [f"Checklist: {box}" for box in asked_boxes if not boxes.get(key(box))]
    return missing


def main():
    event = json.loads(Path(os.environ["GITHUB_EVENT_PATH"]).read_text(encoding="utf-8"))
    missing = missing_answers(TEMPLATE.read_text(encoding="utf-8"), event["pull_request"]["body"] or "")
    if not missing:
        print("The template is filled in.")
        return
    report = "\n".join([
        "## The pull request template is not filled in",
        "",
        "Edit your pull request's description and add:",
        "",
        *[f"- {item}" for item in missing],
        "",
        f"What belongs in this list: {RULES}VISION.md",
        f"Template to copy: {RULES}.github/PULL_REQUEST_TEMPLATE.md?plain=1",
        "",
        "This check runs again when you save the description.",
    ])
    print(report)
    if summary := os.environ.get("GITHUB_STEP_SUMMARY"):
        Path(summary).write_text(report + "\n", encoding="utf-8")
    print(f"::error title=PR template is not filled in::Edit the description to follow the template. "
          f"What belongs in this list: {RULES}VISION.md")
    sys.exit(1)


if __name__ == "__main__":
    main()
