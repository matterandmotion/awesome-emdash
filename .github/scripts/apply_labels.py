#!/usr/bin/env python3
"""
Apply the health check's automatic labels to README.md (in place), keeping the labels people set by hand,
then move entries in or out of the "Not Yet Updated for 1.x" section.

  Automatic (from health.json):  Admin install, Pre-1.0, Inactive, Closed source
  Kept from the README:          External account, Paid

Entry format: - [Name](url) - Description. ([Source](...), [npm](...)) *[Admin install](registry-page) · External account*
The Admin install label links to the registry page and replaces a separate "Registry" link.

Pre-1.0 moves (CONTRIBUTING.md): from PENDING_FROM on, entries still marked Pre-1.0 move to the "Not Yet Updated for 1.x"
section, under "### From <their section>". Entries there that no longer have the label go back to their section in
alphabetical order. The section and its Contents line are rebuilt on every run and removed when empty. Re-running is safe.

Usage: python3 .github/scripts/apply_labels.py [--readme README.md] [--proposed health.json] [--changes label-changes.md]
                                               [--today YYYY-MM-DD]
"""
import argparse
import datetime as dt
import json
import re

REGISTRY_BASE = "https://plugins.emdashcms.com"
LABEL_ORDER = ["Admin install", "External account", "Paid", "Pre-1.0", "Inactive", "Closed source"]
MANUAL = {"External account", "Paid"}
ENTRY_RE = re.compile(r"^(- \[((?:[^\[\]]|\[[^\]]*\])*)\]\(([^)\s]+)\) - )(.*)$")
LABELS_RE = re.compile(r" \*((?:\[)?(?:" + "|".join(re.escape(l) for l in LABEL_ORDER) + r")[^*]*)\*$")
SEC_RE = re.compile(r" \((\[[^\]]+\]\([^)\s]+\)(?:, \[[^\]]+\]\([^)\s]+\))*)\)$")
LINK_RE = re.compile(r"\[([^\]]+)\]\(([^)\s]+)\)")

PENDING = "Not Yet Updated for 1.x"
PENDING_FROM = dt.date(2026, 12, 28)  # "entries still marked Pre-1.0 after December 27, 2026 move"
PENDING_BEFORE = "AI & Agents"  # the section sits right after Plugins
PENDING_INTRO = ("*Projects whose `package.json` still only allows EmDash 0.x, so they may not work on a current site. "
                 "The monthly health check moves each one back to its section once it allows 1.x.*")


def existing_labels(text):
    """Label names in an entry's trailing emphasis, e.g. '[Admin install](...) · Paid' -> {'Admin install', 'Paid'}."""
    return {re.sub(r"^\[([^\]]+)\]\(.*\)$", r"\1", part.strip()) for part in text.split("·")}


def labels_of(line):
    em = ENTRY_RE.match(line)
    ml = LABELS_RE.search(em.group(4)) if em else None
    return existing_labels(ml.group(1)) if ml else set()


def sort_key(line):
    """Community sections are alphabetical, ignoring case, backticks, and punctuation."""
    return re.sub(r"[^a-z0-9]", "", ENTRY_RE.match(line).group(2).lower())


def anchor(heading):
    """GitHub's heading anchor: 'AI & Agents' -> 'ai--agents'."""
    return re.sub(r"[^\w\- ]", "", heading.lower()).replace(" ", "-")


def entry_ref(line):
    em = ENTRY_RE.match(line)
    return f"[{em.group(2)}]({em.group(3)})"


def insert_sorted(lines, heading, entry):
    """Insert an entry into the list under `heading`, keeping it alphabetical. Returns False if the heading is gone."""
    if heading not in lines:
        return False
    start = lines.index(heading) + 1
    end = next((j for j in range(start, len(lines)) if lines[j].startswith("#")), len(lines))
    items = [j for j in range(start, end) if lines[j].startswith("- ")]
    if items:
        pos = next((j for j in items if sort_key(lines[j]) > sort_key(entry)), items[-1] + 1)
        lines.insert(pos, entry)
    else:  # the list was emptied: start a new one after the section intro
        last = max(j for j in range(start - 1, end) if lines[j].strip())
        lines[last + 1:last + 1] = ["", entry]
    return True


def apply_labels(lines, proposed, changes):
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


def move_pending(lines, proposed, today, changes):
    # 1. Take the section out, keeping its entries by the section they came from.
    pending = {}
    if f"## {PENDING}" in lines:
        s = lines.index(f"## {PENDING}")
        e = next((j for j in range(s + 1, len(lines)) if lines[j].startswith("## ")), len(lines))
        sec = None
        for l in lines[s:e]:
            if l.startswith("### From "):
                sec = l[len("### From "):]
            elif l.startswith("- [") and sec:
                pending.setdefault(sec, []).append(l)
        del lines[s:e]

    # 2. Entries that allow 1.x again go back to their section.
    for sec in list(pending):
        for l in list(pending[sec]):
            if "Pre-1.0" not in labels_of(l) and insert_sorted(lines, f"### {sec}", l):
                pending[sec].remove(l)
                changes.append(f"- {entry_ref(l)}: moved back to {sec}")

    # 3. After the deadline, entries still marked Pre-1.0 move in.
    if today >= PENDING_FROM:
        sec, keep = None, []
        for l in lines:
            if l.startswith("## ") or l.startswith("### "):
                sec = l.lstrip("#").strip()
            em = ENTRY_RE.match(l)
            if em and em.group(3) in proposed and proposed[em.group(3)].get("section") == sec and "Pre-1.0" in labels_of(l):
                pending.setdefault(sec, []).append(l)
                changes.append(f"- {entry_ref(l)}: moved from {sec} to {PENDING}")
                continue
            keep.append(l)
        lines[:] = keep

    # 4. Rebuild the section (in the order of the sections it draws from) and its Contents line.
    toc = f"- [{PENDING}](#{anchor(PENDING)})"
    lines[:] = [l for l in lines if l != toc]
    order = [l[4:] for l in lines if l.startswith("### ")]
    secs = sorted((s for s in pending if pending[s]), key=lambda s: order.index(s) if s in order else len(order))
    if not secs:
        return
    block = [f"## {PENDING}", "", PENDING_INTRO, ""]
    for s in secs:
        block += [f"### From {s}", ""] + sorted(pending[s], key=sort_key) + [""]
    block += ["---", ""]  # each top-level section follows a rule; step 1 removes this one with the section
    at = lines.index(f"## {PENDING_BEFORE}")
    lines[at:at] = block
    lines.insert(lines.index(f"- [{PENDING_BEFORE}](#{anchor(PENDING_BEFORE)})"), toc)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--readme", default="README.md")
    ap.add_argument("--proposed", default="health.json")
    ap.add_argument("--changes", default="label-changes.md", help="Markdown list of what changed, for the PR body")
    ap.add_argument("--today", type=dt.date.fromisoformat, default=dt.datetime.now(dt.timezone.utc).date(),
                    help="date to apply the Pre-1.0 move rule for (for testing)")
    args = ap.parse_args()

    proposed = {e["url"]: e for e in json.load(open(args.proposed, encoding="utf-8"))["entries"]}
    lines = open(args.readme, encoding="utf-8").read().split("\n")
    changes = []
    apply_labels(lines, proposed, changes)
    move_pending(lines, proposed, args.today, changes)

    open(args.readme, "w", encoding="utf-8").write("\n".join(lines))
    body = ["Changes from the monthly health check:", ""] + (changes or ["- None."])
    open(args.changes, "w", encoding="utf-8").write("\n".join(body) + "\n")
    print(f"{len(changes)} changes")


if __name__ == "__main__":
    main()
