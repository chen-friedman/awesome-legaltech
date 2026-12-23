"""Check the list's structure and the health of the projects in it.

Usage: check_entries.py [--base OLD_README | --all]

Structure is always checked. --base also looks up the entries that are new
compared with OLD_README; --all looks up every entry.
Errors fail the run. Warnings need a person's judgment.
"""
import argparse
import json
import os
import re
import sys
import urllib.error
import urllib.request
from datetime import datetime, timedelta, timezone

ROW = re.compile(r"^\| \*\*\[([^\]]+)\]\(([^)]+)\)\*\*")
REPO = re.compile(r"^https://github\.com/([\w.-]+/[\w.-]+?)/?$")
DATA_SECTIONS = {"Datasets & Benchmarks", "Legal NLP Libraries & Models"}
CONTENTS = {"Table of Contents", "תוכן עניינים"}

errors, warnings = [], []


def key(url):
    return url.rstrip("/").lower()


def parse(text):
    """Return (entries, contents counts); an entry is a dict."""
    entries, counts, section, table, header = [], {}, "", 0, []
    previous = ""
    for line in text.splitlines():
        if line.startswith("## "):
            section = line[3:].strip()
        if line.startswith("|") and not previous.startswith("|"):
            table += 1
            header = [c.strip(" *") for c in line.strip().strip("|").split("|")]
        if section in CONTENTS and (m := re.match(r"\| \[(.+?)\]\(#.*?\) \| (\d+) \|", line)):
            counts[m[1]] = int(m[2])
        if m := ROW.match(line):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            entries.append(dict(name=m[1], url=m[2], section=section, table=table,
                                cells=cells, header=header))
        previous = line
    return entries, counts


def check_structure(filename, entries, counts):
    seen = {}
    for e in entries:
        if len(e["cells"]) != len(e["header"]):
            errors.append(f"{filename}: **{e['name']}** has {len(e['cells'])} columns; its table has {len(e['header'])}.")
        if key(e["url"]) in seen:
            errors.append(f"{filename}: **{e['name']}** is listed twice.")
        seen[key(e["url"])] = e
    for a, b in zip(entries, entries[1:]):
        if a["table"] == b["table"] and a["name"].lower() > b["name"].lower():
            errors.append(f"{filename}: **{b['name']}** should come before **{a['name']}** (alphabetical order).")
    for section in dict.fromkeys([*counts, *(e["section"] for e in entries)]):
        actual = sum(e["section"] == section for e in entries)
        if counts.get(section) != actual:
            errors.append(f"{filename}: the table of contents says {counts.get(section)} for “{section}”, but it has {actual}.")


def api(path):
    request = urllib.request.Request("https://api.github.com/" + path)
    if token := os.environ.get("GITHUB_TOKEN"):
        request.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.load(response)


def check_project(e):
    m = REPO.match(e["url"])
    if not m:
        if not args.all and not e["url"].startswith("https://github.com/"):
            warnings.append(f"**{e['name']}** does not link to a GitHub repository. Check its license and source by hand.")
        return
    try:
        repo = api("repos/" + m[1])
        commit = api(f"repos/{m[1]}/commits?per_page=1")[0]["commit"]["committer"]["date"]
    except urllib.error.HTTPError as error:
        if error.code == 404:
            errors.append(f"**{e['name']}**: repository not found.")
        else:
            warnings.append(f"**{e['name']}**: could not be checked (HTTP {error.code}).")
        return
    except (OSError, LookupError) as error:
        warnings.append(f"**{e['name']}**: could not be checked ({error}).")
        return
    if repo["archived"]:
        errors.append(f"**{e['name']}** is archived.")
    if repo["full_name"].lower() != m[1].lower():
        warnings.append(f"**{e['name']}** has moved to {repo['full_name']}.")
    now = datetime.now(timezone.utc)
    age = now - datetime.fromisoformat(commit.replace("Z", "+00:00"))
    if age > timedelta(days=365) and e["section"] not in DATA_SECTIONS and "last commit" not in e["cells"][1]:
        warnings.append(f"**{e['name']}**: last commit was {commit[:10]}, more than 12 months ago.")
    if now - datetime.fromisoformat(repo["created_at"].replace("Z", "+00:00")) < timedelta(days=90):
        warnings.append(f"**{e['name']}** is less than 90 days old.")
    found = (repo["license"] or {}).get("spdx_id")
    if "License" in e["header"] and len(e["cells"]) == len(e["header"]):
        listed = e["cells"][e["header"].index("License")]
        if not found:
            warnings.append(f"**{e['name']}**: GitHub finds no license file (listed as {listed}).")
        elif found == "NOASSERTION":
            if not args.all:
                warnings.append(f"**{e['name']}**: GitHub cannot identify the license. Read it by hand.")
        elif found.lower() not in listed.lower():
            errors.append(f"**{e['name']}** is listed as {listed}, but GitHub reports {found}.")
    elif not found and not args.all:
        warnings.append(f"**{e['name']}**: GitHub finds no license file.")


parser = argparse.ArgumentParser()
group = parser.add_mutually_exclusive_group()
group.add_argument("--base")
group.add_argument("--all", action="store_true")
args = parser.parse_args()

read = lambda path: parse(open(path, encoding="utf-8").read())
english, english_counts = read("README.md")
hebrew, hebrew_counts = read("README_HE.md")
check_structure("README.md", english, english_counts)
check_structure("README_HE.md", hebrew, hebrew_counts)

hebrew_urls, english_urls = {key(e["url"]) for e in hebrew}, {key(e["url"]) for e in english}
for e in english:
    if key(e["url"]) not in hebrew_urls:
        warnings.append(f"**{e['name']}** is missing from README_HE.md.")
for e in hebrew:
    if key(e["url"]) not in english_urls:
        warnings.append(f"**{e['name']}** is in README_HE.md but not in README.md.")

targets = []
if args.all:
    targets = english
elif args.base:
    old = {key(e["url"]) for e in read(args.base)[0]}
    targets = [e for e in english if key(e["url"]) not in old]
for e in targets:
    check_project(e)

report = [f"## Entry check\n\n{len(english)} entries, {len(targets)} looked up.\n"]
for title, items in (("Errors", errors), ("Warnings", warnings)):
    if items:
        report.append(f"### {title}\n\n" + "\n".join("- " + i for i in items) + "\n")
if not errors and not warnings:
    report.append("No problems found.\n")
report = "\n".join(report)
sys.stdout.reconfigure(encoding="utf-8")
print(report)
if path := os.environ.get("GITHUB_STEP_SUMMARY"):
    with open(path, "a", encoding="utf-8") as f:
        f.write(report)
sys.exit(bool(errors))
