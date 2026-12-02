#!/usr/bin/env python3
"""Rank open issues by contention: who already has a PR or an assignee on them.

Usage:
    python3 issue_contention_scan.py owner/repo [--label bug] [--limit 50] [--pages 2]

Auth: GITHUB_TOKEN env var (preferred), or --token-file FILE holding the
      raw token on one line, or an assignment such as TOKEN = "<token>".

Every issue is tagged one of:
    CLEAN           no PR cross-reference and no assignee -> claimable
    xref:123:open   a pull request already references it
    asg:login       assigned to somebody

Critical detail: a `cross-referenced` event can originate from another ISSUE
(a parent epic linking its child, a duplicate report). Only a source issue that
carries `pull_request` is real work in flight. Counting issue-to-issue links
makes an untouched feature stack look fully contested.
"""
import argparse
import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request


def load_token(args):
    if args.token_file and os.path.exists(args.token_file):
        text = open(args.token_file).read()
        match = re.search(r'TOKEN\s*=\s*["\']([^"\']+)["\']', text)
        if match:
            return match.group(1)
    return os.environ.get("GITHUB_TOKEN", "")


def gh(url, token):
    req = urllib.request.Request(
        url,
        headers={
            "Accept": "application/vnd.github+json",
            "User-Agent": "contention-scan",
            "Authorization": "token " + token,
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            body = resp.read().decode()
            return json.loads(body) if body else {}
    except Exception as exc:
        return {"error": str(exc)}


def classify(repo, number, token):
    timeline = gh(
        "https://api.github.com/repos/%s/issues/%s/timeline?per_page=100" % (repo, number),
        token,
    )
    events = timeline if isinstance(timeline, list) else []
    prs, assignees = [], []
    for event in events:
        if not isinstance(event, dict):
            continue
        if event.get("event") == "cross-referenced":
            source = (event.get("source") or {}).get("issue") or {}
            if source.get("pull_request"):  # issue-to-issue links are not contention
                prs.append(str(source.get("number")) + ":" + str(source.get("state")))
        elif event.get("event") == "assigned":
            assignees.append((event.get("assignee") or {}).get("login", "?"))
    if prs:
        return "xref:" + ",".join(prs)
    if assignees:
        return "asg:" + ",".join(assignees)
    return "CLEAN"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("repo", help="owner/repo")
    parser.add_argument("--label")
    parser.add_argument("--limit", type=int, default=50)
    parser.add_argument("--pages", type=int, default=2)
    parser.add_argument(
        "--token-file",
        default=None,
        help="file holding a GitHub token (default: use $GITHUB_TOKEN)",
    )
    args = parser.parse_args()

    token = load_token(args)
    if not token:
        sys.exit("no token: set GITHUB_TOKEN or pass --token-file")

    query = "repo:%s is:issue is:open sort:created-desc" % args.repo
    if args.label:
        query += ' label:"%s"' % args.label

    rows = []
    seen = set()
    for page in range(1, args.pages + 1):
        url = "https://api.github.com/search/issues?q=%s&per_page=50&page=%d" % (
            urllib.parse.quote(query),
            page,
        )
        data = gh(url, token)
        if data.get("error"):
            print("search error: " + data["error"], file=sys.stderr)
            break
        items = data.get("items") or []
        if not items:
            break
        for item in items:
            number = item["number"]
            if number in seen or len(rows) >= args.limit:
                continue
            seen.add(number)
            rows.append(
                {
                    "n": number,
                    "created": item["created_at"][:10],
                    "comments": item.get("comments", 0),
                    "flag": classify(args.repo, number, token),
                    "labels": [label["name"] for label in item.get("labels", [])],
                    "title": item.get("title", ""),
                }
            )
            time.sleep(0.15)

    for row in rows:
        print(
            "%s\t%s\tc=%s\t%s\t%s\t%s"
            % (row["n"], row["created"], row["comments"], row["flag"], row["labels"], row["title"][:95])
        )

    clean = [row for row in rows if row["flag"] == "CLEAN"]
    print("\nscanned=%d clean=%d" % (len(rows), len(clean)))
    for row in clean:
        print("CLEAN: %s %s" % (row["n"], row["title"]))
    if rows and len(clean) / float(len(rows)) < 0.1:
        print(
            "\nSaturated repo: under 10 percent of open issues are claimable. Stop sniping"
            " single issues; look for a maintainer-authored epic split into sub-issues."
        )


if __name__ == "__main__":
    main()
