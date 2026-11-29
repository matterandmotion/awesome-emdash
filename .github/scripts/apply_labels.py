#!/usr/bin/env python3
"""
Apply the health check's automatic labels to README.md (in place), keeping the labels people set by hand.

  Automatic (from health.json):  Admin install, Pre-1.0, Inactive, Closed source
  Kept from the README:          External account, Paid

Entry format: - [Name](url) - Description. ([Source](...), [npm](...)) *[Admin install](registry-page) · External account*
The Admin install label links to the registry page and replaces a separate "Registry" link. Re-running is safe.

Usage: python3 .github/scripts/apply_labels.py [--readme README.md] [--proposed health.json] [--changes label-changes.md]
"""
import argparse
import json
import re

REGISTRY_BASE = "https://plugins.emdashcms.com"
LABEL_ORDER = ["Admin install", "External account", "Paid", "Pre-1.0", "Inactive", "Closed source"]
MANUAL = {"External account", "Paid"}
ENTRY_RE = re.compile(r"^(- \[((?:[^\[\]]|\[[^\]]*\])*)\]\(([^)\s]+)\) - )(.*)$")
LABELS_RE = re.compile(r" \*((?:\[)?(?:" + "|".join(re.escape(l) for l in LABEL_ORDER) + r")[^*]*)\*$")
SEC_RE = re.compile(r" \((\[[^\]]+\]\([^)\s]+\)(?:, \[[^\]]+\]\([^)\s]+\))*)\)$")
LINK_RE = re.compile(r"\[([^\]]+)\]\(([^)\s]+)\)")


def existing_labels(text):
    """Label names in an entry's trailing emphasis, e.g. '[Admin install](...) · Paid' -> {'Admin install', 'Paid'}."""
    return {re.sub(r"^\[([^\]]+)\]\(.*\)$", r"\1", part.strip()) for part in text.split("·")}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--readme", default="README.md")
    ap.add_argument("--proposed", default="health.json")
    ap.add_argument("--changes", default="label-changes.md", help="Markdown list of what changed, for the PR body")
    args = ap.parse_args()

    proposed = {e["url"]: e for e in json.load(open(args.proposed, encoding="utf-8"))["entries"]}
    lines = open(args.readme, encoding="utf-8").read().split("\n")
    changes = []

    for i, line in enumerate(lines):
        em = ENTRY_RE.match(line)
        if not em or em.group(3) not in proposed:  # only entries the health check looked at
            continue
        head, name, url, rest = em.groups()
        old = set()
        ml = LABELS_RE.search(rest)
        if ml:
            old = existing_labels(ml.group(1))
            rest = rest[: ml.start()]
        sec = []
        ms = SEC_RE.search(rest)
        if ms:
            sec = LINK_RE.findall(ms.group(1))
            rest = rest[: ms.start()]
        p = proposed[url]
        labels = set(p.get("labels", [])) | (old & MANUAL)

        reg_link = None
        if "Admin install" in labels:
            reg_sec = [(t, u) for t, u in sec if t.lower() == "registry"]
            if reg_sec:
                reg_link = reg_sec[0][1]
                sec.remove(reg_sec[0])
            elif not url.lower().startswith(REGISTRY_BASE) and p.get("registry_url") and p["registry_url"] not in (head + rest).lower():
                reg_link = p["registry_url"]

        out = head + rest
        if sec:
            out += " (" + ", ".join(f"[{t}]({u})" for t, u in sec) + ")"
        ordered = [l for l in LABEL_ORDER if l in labels]
        if ordered:
            out += " *" + " · ".join(f"[{l}]({reg_link})" if l == "Admin install" and reg_link else l for l in ordered) + "*"
        if out != line:
            added, removed = labels - old, old - labels
            what = ", ".join([f"+ {l}" for l in LABEL_ORDER if l in added] + [f"- {l}" for l in LABEL_ORDER if l in removed]) or "link format"
            if "Admin install" in added and re.match(r"Sandboxed\b", rest):
                what += " (the description starts with \"Sandboxed\"; drop it, since the label now says so)"
            changes.append(f"- [{name}]({url}): {what}")
            lines[i] = out

    open(args.readme, "w", encoding="utf-8").write("\n".join(lines))
    body = ["Label changes from the monthly health check:", ""] + (changes or ["- None."])
    open(args.changes, "w", encoding="utf-8").write("\n".join(body) + "\n")
    print(f"{len(changes)} entries changed")


if __name__ == "__main__":
    main()
