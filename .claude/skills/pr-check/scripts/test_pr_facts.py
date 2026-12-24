#!/usr/bin/env python3
"""Run with: python3 .claude/skills/pr-check/scripts/test_pr_facts.py"""
import contextlib
import io
import json
import unittest
from unittest import mock

import pr_facts
from pr_facts import added_links, greptile_facts, impact_floor

HEAD = "a" * 40
OLD = "b" * 40
BOT = {"login": "greptile-apps[bot]"}


def changed(name, status="modified", patch="+x", **extra):
    return {"filename": name, "status": status, "patch": patch, "changes": 1, **extra}


def check(slug="greptile-apps", status="completed", conclusion="success", id=1):
    return {"id": id, "app": {"slug": slug}, "status": status, "conclusion": conclusion}


def summary(user, sha, score=5):
    return {"user": user, "updated_at": "2026-12-24T00:00:00Z",
            "body": f"<h2>Confidence Score: {score}/5</h2> commit/{sha}"}


class ImpactFloor(unittest.TestCase):
    def level(self, *files):
        return impact_floor(files)[0]

    def test_a_list_entry_is_small(self):
        self.assertEqual(self.level(changed("implementations/README.md")), "small")

    def test_a_skill_is_at_least_medium(self):
        self.assertEqual(self.level(changed("skills/capacity-planning/SKILL.md")), "medium")

    def test_what_runs_or_configures_is_large(self):
        for name in ("skills/x/scripts/run.py", ".github/workflows/ci.yml", "greptile.json",
                     ".claude/skills/pr-check/SKILL.md", ".claude-plugin/plugin.json", "CLAUDE.md", "Makefile"):
            self.assertEqual(self.level(changed(name)), "large", name)

    def test_one_risky_file_among_many_decides(self):
        self.assertEqual(self.level(changed("README.md"), changed("a.sh"), changed("b.md")), "large")

    def test_a_rename_cannot_hide_the_original_path(self):
        moved = changed("docs/old.md", "renamed", previous_filename=".github/workflows/ci.yml")
        self.assertEqual(self.level(moved), "large")

    def test_a_missing_diff_is_large(self):
        hidden = changed("README.md")
        del hidden["patch"]
        self.assertEqual(self.level(hidden), "large")

    def test_a_deleted_page_is_not_small(self):
        self.assertEqual(self.level(changed("verticals/cpg/README.md", "removed")), "medium")


class Greptile(unittest.TestCase):
    def test_no_check_means_not_reviewed(self):
        self.assertEqual(greptile_facts(HEAD, [], [], [])["state"], "not_reviewed")

    def test_another_app_cannot_stand_in(self):
        self.assertEqual(greptile_facts(HEAD, [check(slug="github-actions")], [], [])["state"], "not_reviewed")

    def test_a_rerun_in_progress_replaces_the_old_result(self):
        runs = [check(id=2, status="in_progress", conclusion=None), check(id=1)]
        self.assertEqual(greptile_facts(HEAD, runs, [], [])["state"], "running")

    def test_a_failed_review_is_not_reviewed(self):
        self.assertEqual(greptile_facts(HEAD, [check(conclusion="failure")], [], [])["state"], "failure")

    def test_score_comes_only_from_greptile(self):
        forged = summary({"login": "contributor"}, HEAD)
        self.assertIsNone(greptile_facts(HEAD, [check()], [], [forged])["score"])
        self.assertEqual(greptile_facts(HEAD, [check()], [], [forged, summary(BOT, HEAD, 3)])["score"], "3/5")

    def test_score_for_an_older_commit_is_dropped(self):
        self.assertIsNone(greptile_facts(HEAD, [check()], [], [summary(BOT, OLD)])["score"])

    def test_findings_keep_severity_and_skip_other_people(self):
        def comment(login, reply=None):
            return {"user": {"login": login}, "in_reply_to_id": reply, "path": "README.md", "line": 3,
                    "body": '<img alt="P1" src="x"> **Link is dead**\n\nDetails', "original_commit_id": HEAD,
                    "html_url": "https://example.com"}
        found = greptile_facts(HEAD, [], [comment(BOT["login"]), comment("contributor"), comment(BOT["login"], 7)], [])
        self.assertEqual([(f["severity"], f["title"]) for f in found["findings"]], [("P1", "Link is dead")])


class Links(unittest.TestCase):
    def test_only_added_links_once_each(self):
        patch = " https://old.example\n-https://gone.example\n+- **GitHub**: https://a.example/x.\n+[b](https://b.example) https://a.example/x"
        self.assertEqual(added_links([changed("README.md", patch=patch)]), ["https://a.example/x", "https://b.example"])


class Main(unittest.TestCase):
    def run_main(self, last_head):
        heads = iter([HEAD, last_head])

        def fake_gh(path):
            if "/files" in path:
                return [changed("README.md", additions=1, deletions=0)]
            if "/check-runs" in path:
                return {"check_runs": []}
            if "/comments" in path:
                return []
            return {"number": 5, "title": "t", "user": {"login": "u"}, "author_association": "NONE", "state": "open",
                    "draft": False, "mergeable_state": "clean", "changed_files": 1, "head": {"sha": next(heads)}}

        out = io.StringIO()
        with mock.patch.object(pr_facts, "gh", fake_gh), mock.patch("sys.argv", ["pr_facts.py", "5"]), \
                contextlib.redirect_stdout(out):
            pr_facts.main()
        return json.loads(out.getvalue())

    def test_report_includes_every_diff(self):
        self.assertEqual(self.run_main(HEAD)["files"][0]["patch"], "+x")

    def test_a_push_during_the_read_stops_the_report(self):
        with self.assertRaises(SystemExit):
            self.run_main(OLD)


if __name__ == "__main__":
    unittest.main()
