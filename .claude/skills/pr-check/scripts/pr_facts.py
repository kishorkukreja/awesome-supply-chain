#!/usr/bin/env python3
"""Print the facts pr-check needs about one pull request, as JSON.

Reads through `gh api` only. It never checks out or runs the pull request's code.
"""
import json
import re
import subprocess
import sys

REPO = "kishorkukreja/awesome-supply-chain"
GREPTILE_APP = "greptile-apps"
GREPTILE_USER = "greptile-apps[bot]"

LEVELS = ["small", "medium", "large"]
# First match wins, so the most dangerous paths come first.
IMPACT_RULES = [
    (r"^(\.github|\.claude|\.claude-plugin|\.codex-plugin|\.agents|\.greptile)/|^greptile\.json$",
     "large", "changes automation, review settings or plugin manifests"),
    (r"(^|/)(AGENTS|CLAUDE)\.md$", "large", "gives instructions to agents working in this repository"),
    (r"\.(py|sh|bash|ps1|bat|js|mjs|cjs|ts|ipynb|toml|ya?ml)$", "large", "adds or changes code or configuration"),
    (r"^skills/.", "medium", "changes a skill that is installed on other people's machines"),
    (r"^(VISION\.md|LICENSE)$", "medium", "changes the project's rules or license"),
    (r"\.(md|csv|txt|png|jpe?g|webp)$", "small", None),
]


def impact_of(path):
    for pattern, level, reason in IMPACT_RULES:
        if re.search(pattern, path, re.IGNORECASE):
            return level, reason
    return "large", "unrecognized file type"


def impact_floor(files):
    """The lowest impact rating allowed for these files, with the reasons for it."""
    level, reasons = "small", []
    for f in files:
        # A renamed file counts under both names, so a move cannot hide where it came from.
        for path in filter(None, [f["filename"], f.get("previous_filename")]):
            found, reason = impact_of(path)
            if reason:
                reasons.append(f"{path}: {reason}")
            level = max(level, found, key=LEVELS.index)
        if "patch" not in f and f.get("changes", 0) > 0:
            level = "large"
            reasons.append(f"{f['filename']}: GitHub shows no diff, so read the file itself")
        if f["status"] == "removed":
            level = max(level, "medium", key=LEVELS.index)
            reasons.append(f"{f['filename']}: file deleted")
    return level, reasons


def added_links(files):
    links = []
    for f in files:
        for line in f.get("patch", "").splitlines():
            if line.startswith("+"):
                links += [u.rstrip(".,;") for u in re.findall(r"https?://[^\s)>\]\"'`]+", line)]
    return list(dict.fromkeys(links))


def severity(body):
    match = re.search(r'alt="(P\d)"', body)
    return match.group(1) if match else "unlabelled"


def greptile_facts(head_sha, checks, review_comments, issue_comments):
    """Greptile's results, taken only from what its own GitHub App wrote."""
    runs = [c for c in checks if c["app"]["slug"] == GREPTILE_APP]
    if not runs:
        state = "not_reviewed"
    else:
        latest = max(runs, key=lambda c: c["id"])
        if latest["status"] != "completed":
            state = "running"
        else:
            state = "reviewed" if latest["conclusion"] in ("success", "neutral") else latest["conclusion"]

    findings = []
    for c in review_comments:
        if c["user"]["login"] != GREPTILE_USER or c.get("in_reply_to_id"):
            continue
        title = re.search(r"\*\*(.+?)\*\*", c["body"])
        findings.append({
            "severity": severity(c["body"]),
            "title": title.group(1) if title else c["body"][:120],
            "path": c["path"],
            "line": c.get("line"),
            "raised_on": c["original_commit_id"][:7],
            "url": c["html_url"],
        })

    score = None
    own = [c for c in issue_comments if c["user"]["login"] == GREPTILE_USER]
    for c in sorted(own, key=lambda c: c["updated_at"]):
        match = re.search(r"Confidence Score:\s*(\d)/5", c["body"])
        if match:
            # A score from an earlier commit says nothing about this one.
            score = f"{match.group(1)}/5" if head_sha in c["body"] else None
    return {"state": state, "score": score, "findings": findings}


def gh(path):
    result = subprocess.run(["gh", "api", path], capture_output=True, text=True)
    if result.returncode:
        sys.exit(f"gh api {path} failed: {result.stderr.strip()}")
    return json.loads(result.stdout)


def gh_all(path, key=None):
    items, page = [], 1
    while True:
        data = gh(f"{path}?per_page=100&page={page}")
        batch = data[key] if key else data
        items += batch
        if len(batch) < 100:
            return items
        page += 1


def main():
    if len(sys.argv) != 2 or not sys.argv[1].isdigit():
        sys.exit("usage: pr_facts.py <pull request number>")
    base = f"repos/{REPO}"
    pull = f"{base}/pulls/{sys.argv[1]}"
    pr = gh(pull)
    head = pr["head"]["sha"]
    files = gh_all(f"{pull}/files")
    if len(files) != pr["changed_files"]:
        sys.exit(f"read {len(files)} of {pr['changed_files']} changed files; check this one by hand")
    level, reasons = impact_floor(files)
    facts = {
        "number": pr["number"],
        "title": pr["title"],
        "author": pr["user"]["login"],
        "author_association": pr["author_association"],
        "state": pr["state"],
        "draft": pr["draft"],
        "mergeable_state": pr["mergeable_state"],
        "head_sha": head,
        "files": [{k: f[k] for k in ("filename", "status", "additions", "deletions", "patch") if k in f} for f in files],
        "impact_floor": level,
        "impact_reasons": reasons,
        "links_added": added_links(files),
        "greptile": greptile_facts(
            head,
            gh_all(f"{base}/commits/{head}/check-runs", "check_runs"),
            gh_all(f"{pull}/comments"),
            gh_all(f"{base}/issues/{pr['number']}/comments"),
        ),
    }
    # The requests above are separate, so a push between them would mix two commits.
    if gh(pull)["head"]["sha"] != head:
        sys.exit("the pull request changed while it was being read; run this again")
    print(json.dumps(facts, indent=2))


if __name__ == "__main__":
    main()
