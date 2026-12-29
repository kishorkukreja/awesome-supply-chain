#!/usr/bin/env python3
"""Run with: python3 .github/scripts/test_check_pr_description.py"""
import re
import unittest

from check_pr_description import TEMPLATE, missing_answers

BLANK = TEMPLATE.read_text(encoding="utf-8")
ENTRY, CHANGE = "## If you are adding an entry", "## If you are changing something already here"


def without(text, heading):
    return re.sub(re.escape(heading) + r".*?(?=\n## )", "", text, flags=re.DOTALL)


def fill(text):
    text = re.sub(r"^(- \*\*.*)$", r"\1 an answer", text, flags=re.MULTILINE)
    text = text.replace("- [ ]", "- [x]")
    return text.replace("## What does this change?\n", "## What does this change?\n\nAdds a tool.\n")


ENTRY_ONLY = without(fill(BLANK), CHANGE)


class Description(unittest.TestCase):
    def missing(self, description):
        return missing_answers(BLANK, description)

    def test_a_filled_in_section_of_either_kind_passes(self):
        self.assertEqual(self.missing(ENTRY_ONLY), [])
        self.assertEqual(self.missing(without(fill(BLANK), ENTRY)), [])

    def test_a_leftover_blank_section_is_fine(self):
        blank_change = BLANK[BLANK.index(CHANGE):BLANK.index("## Checklist")]
        self.assertEqual(self.missing(ENTRY_ONLY.replace("## Checklist", blank_change + "## Checklist")), [])

    def test_the_untouched_template_and_an_empty_description_fail(self):
        for text in (BLANK, "", "Adds my tool: https://example.com"):
            missing = self.missing(text)
            self.assertIn("What does this change?", missing)
            self.assertTrue(any(ENTRY[3:] in m and CHANGE[3:] in m for m in missing))
            self.assertEqual(sum(m.startswith("Checklist") for m in missing), 5)

    def test_one_blank_answer_is_named(self):
        text = ENTRY_ONLY.replace("- **License:** an answer", "- **License:**")
        self.assertEqual(self.missing(text), ["License:"])

    def test_one_unticked_box_is_named(self):
        text = ENTRY_ONLY.replace("- [x] Every link", "- [ ] Every link")
        self.assertEqual(len(self.missing(text)), 1)
        self.assertIn("Every link", self.missing(text)[0])

    def test_answers_may_start_on_the_next_line(self):
        text = ENTRY_ONLY.replace("- **License:** an answer", "- **License:**\n  MIT")
        self.assertEqual(self.missing(text), [])

    def test_answers_hidden_in_comments_do_not_count(self):
        for hidden in ("<!-- MIT -->", "<!-- MIT"):
            self.assertIn("License:", self.missing(ENTRY_ONLY.replace("**License:** an answer", "**License:** " + hidden)))

    def test_windows_line_endings_and_text_added_by_bots_are_fine(self):
        text = ENTRY_ONLY.replace("\n", "\r\n") + "\r\n<!-- greptile_comment -->\r\n<h2>Confidence Score: 5/5</h2>"
        self.assertEqual(self.missing(text), [])


if __name__ == "__main__":
    unittest.main()
