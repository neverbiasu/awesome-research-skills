#!/usr/bin/env python3
"""PR check: a PR that adds an entry must have the PR template filled in and the human review ticked.

Reads the PR description from $PR_BODY. Run on the merge commit, so HEAD^1 is the base branch."""
import os
import re
import subprocess
import sys

SECTIONS = ["Closest existing entries", "What it adds", "What it needs to run", "What was checked", "Who made it"]
REVIEW = "Human review"
BOXES = 2


def new_entries(diff):
    """Added entries whose name and link are both new. Same name with another link is a link fix, and
    same link with another name is a rename; neither needs the template."""
    def entries(sign):
        return re.findall(rf"^{re.escape(sign)}- \[([^\]]+)\]\((\S+?)\)", diff, re.M)
    old = entries("-")
    names, links = {n for n, _ in old}, {u for _, u in old}
    return [n for n, u in entries("+") if n not in names and u not in links]


def problems(body):
    body = re.sub(r"<!--.*?-->", "", body.replace("\r\n", "\n"), flags=re.S)
    # Split on the template's own headings only: an answer may hold subheadings or "# comments" in code.
    titles = "|".join(map(re.escape, [*SECTIONS, REVIEW]))
    parts = re.split(rf"^#{{1,6}}[ \t]+({titles})[ \t]*$", body, flags=re.M | re.I)
    found = {h.casefold(): text.strip() for h, text in zip(parts[1::2], parts[2::2])}
    out = [f'"{s}" is missing or empty' for s in SECTIONS if not found.get(s.casefold())]
    if len(re.findall(r"^\s*[-*] \[[xX]\]", found.get(REVIEW.casefold(), ""), re.M)) < BOXES:
        out.append(f'"{REVIEW}": both boxes must be ticked by a person who read the skill')
    return out


if __name__ == "__main__":
    diff = subprocess.run(["git", "diff", "HEAD^1", "HEAD", "--", "README.md"],
                          capture_output=True, text=True, check=True).stdout
    if not new_entries(diff):
        print("No new entry; PR template not required.")
        sys.exit(0)
    errors = problems(os.environ.get("PR_BODY", ""))
    for e in errors:
        print(f"::error::PR description: {e}")
    if errors:
        print("Fill in .github/pull_request_template.md in the PR description; editing it re-runs this check.")
    sys.exit(1 if errors else 0)
