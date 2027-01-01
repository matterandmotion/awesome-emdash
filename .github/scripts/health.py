#!/usr/bin/env python3
"""
Awesome EmDash health check: proposes status labels for list entries and reports entries that need a person.
Read-only: it never edits the README (apply_labels.py does that). Runs monthly in .github/workflows/health.yml.

Automatic labels (see CONTRIBUTING.md):
  Admin install  - listed on the plugin registry (plugins.emdashcms.com)
  Pre-1.0        - its package.json only allows EmDash 0.x (`emdash` or lockstep `@emdash-cms/*` packages)
  Inactive       - no commits (or npm releases) in the last 6 months
  Closed source  - no public repo found (entry, registry page, npm metadata) and no stated license
Also reports archived, moved, or missing repos; registry links that left the registry; and source links to add.

Needs: Python 3.10+, the `gh` CLI with GH_TOKEN set (GitHub GraphQL), network access.
Usage: python3 .github/scripts/health.py [--readme README.md] [--out health-report.md] [--json health.json] [--attention attention.md]
"""
import argparse
import datetime as dt
import html as html_lib
import json
import os
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

import urllib.parse
import urllib.request

REGISTRY_BASE = "https://plugins.emdashcms.com"
USER_AGENT = "awesome-emdash-health-check (+https://github.com/matterandmotion/awesome-emdash)"


def fetch_text(url, timeout=15):
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read().decode("utf-8", errors="replace")


def fetch_json(url, timeout=15):
    return json.loads(fetch_text(url, timeout=timeout))


def crawl_registry_paths(max_pages=100):
    """Every plugin page path, from the paginated registry search (the homepage only shows featured plugins)."""
    paths, seen = [], set()
    for page in range(1, max_pages + 1):
        try:
            html = fetch_text(f"{REGISTRY_BASE}/search?q=&page={page}", timeout=20)
        except Exception as e:
            print(f"Warning: registry search page {page} failed: {e}", file=sys.stderr)
            break
        new = [p for p in re.findall(r'href="(/plugins/@[^"/]+/[^"/?#]+)"', html) if p not in seen]
        if not new:
            break
        seen.update(new)
        paths.extend(new)
    return paths

TODAY = dt.date.today()
INACTIVE_DAYS = 182

# Sections whose entries are installable software. Documentation, article, and showcase sections are not labeled.
LABELED_SECTIONS = {
    "Community Themes", "Starter Kits & Theme Tools", "Official Plugins",
    "SEO & Discovery", "Analytics", "Email & Newsletters", "Notifications & Chat", "Forms, Surveys & CRM",
    "Commerce & Payments", "Memberships & Courses", "Authentication & Access Control", "Security & Site Protection",
    "Accessibility & Privacy", "Translation & Languages", "Media & Images", "Editor & Content Blocks", "Site Features",
    "Page Builders & Layout", "Banners, Popups & Custom Code", "Social & Sharing", "Import, Export & Sync",
    "Editorial Workflow & Maintenance", "Agent Tools & Skills", "Community Developer Tools", "Docker & Self-Hosting",
    "Migration & Import Tools",
}
# Entries still marked Pre-1.0 after Dec 27, 2026 wait here under "### From <section>" (apply_labels.py moves them).
# They are checked as part of the section they came from, so they can move back.
PENDING_SECTION = "Not Yet Updated for 1.x"

# Known outside services, for External account hints (matched case-insensitively as whole words in the entry)
SERVICES = [
    "Resend", "Postmark", "SendGrid", "Mailgun", "Mailjet", "Maileroo", "Brevo", "Mailchimp", "MailerLite", "Amazon SES",
    "AWS", "Lettermint", "Emailit", "Forward Email", "Fastmail", "Twilio", "Slack", "Stripe", "Paystack", "Flutterwave",
    "Mercado Pago", "TapPay", "Zarinpal", "ECPay", "NewebPay", "Medusa", "Buffer", "Calendly", "Cal.com", "Notion",
    "Google Sheets", "Airtable", "DeepL", "Google Translate", "OpenAI", "OpenRouter", "Claude", "HubSpot", "Zapier",
    "PostHog", "Umami Cloud", "Search Console", "Google Tag Manager", "GA4", "CrowdSec", "RankShield", "Railway",
    "Turso", "Dokploy", "Instagram", "Facebook", "LinkedIn", "Threads", "QuickPrice", "Midvash", "NeoDB", "Tracy",
    "Enhancely", "SerpDelta", "WorkPods", "USPS", "Coldtill", "Cloudflare AI Search",
]

GH_RE = re.compile(r"https://github\.com/([\w.-]+)/([\w.-]+)(/tree/[^/\s)]+/([^\s)#?]+))?")
LINK_RE = re.compile(r"\[((?:[^\[\]]|\[[^\]]*\])*)\]\((https?://[^)\s]+)\)")


# ------------------------------------------------------------------ semver (enough of npm's range grammar for this check)
def _nums(v):
    v = v.strip().lstrip("v=").split("-")[0].split("+")[0]
    out = []
    for p in v.split("."):
        if p in ("x", "X", "*", ""):
            break
        if not p.isdigit():
            return None
        out.append(int(p))
    return out[:3]


def _upper(op, nums):
    """Upper bound of one comparator as (version_tuple, inclusive), or 'inf' if unbounded above."""
    pad = lambda n: tuple((n + [0, 0, 0])[:3])
    if op in (">", ">="):
        return "inf"
    if op == "<":
        return (pad(nums), False) if nums else ((0, 0, 0), False)
    if op == "<=":
        if len(nums) == 3:
            return (pad(nums), True)
        bump = nums[:-1] + [nums[-1] + 1] if nums else [0]
        return (pad(bump), False)
    if op == "^":  # ^1.2.3 <2.0.0, ^0.2.3 <0.3.0, ^0.0.3 <0.0.4, ^0 <1.0.0, ^0.0 <0.1.0
        if not nums:
            return "inf"
        if nums[0] > 0 or len(nums) == 1:
            return (pad([nums[0] + 1]), False)
        if nums[1] > 0 or len(nums) == 2:
            return (pad([0, nums[1] + 1]), False)
        return (pad([0, 0, nums[2] + 1]), False)
    if op == "~":
        if not nums:
            return "inf"
        b = [nums[0] + 1] if len(nums) == 1 else [nums[0], nums[1] + 1]
        return (pad(b), False)
    # bare or "=": x-range / exact
    if not nums:
        return "inf"
    if len(nums) == 3:
        return (pad(nums), True)
    return (pad(nums[:-1] + [nums[-1] + 1]), False)


def admits_v1(rng):
    """True if the npm range allows any EmDash >= 1.0.0, False if it is 0.x-only, None if it can't be judged."""
    rng = (rng or "").strip()
    if not rng or re.match(r"^(workspace:|catalog:|npm:|file:|link:|git|https?:|latest|next|\*$|x$)", rng):
        return None if rng not in ("*", "x") else True
    for part in rng.split("||"):
        part = re.sub(r"(<=|>=|<|>|=|\^|~)\s+", r"\1", part.strip())
        m = re.match(r"^(\S+)\s+-\s+(\S+)$", part)
        comps = [("<=", m.group(2))] if m else [re.match(r"^(<=|>=|<|>|=|\^|~)?(.*)$", t).groups() for t in part.split()]
        best = "inf"
        for op, ver in comps:
            nums = _nums(ver)
            if nums is None:
                return None
            ub = _upper(op or "", nums)
            if ub == "inf":
                continue
            if best == "inf" or ub[0] < best[0] or (ub[0] == best[0] and not ub[1]):
                best = ub
        if best == "inf" or best[0] > (1, 0, 0) or (best[0] == (1, 0, 0) and best[1]):
            return True
    return False


# ------------------------------------------------------------------ README parsing
def parse_entries(readme):
    section, pending, out = None, False, []
    for line in open(readme, encoding="utf-8"):
        m = re.match(r"^(#{2,3}) (.+)$", line)
        if m:
            section = m.group(2).strip()
            if m.group(1) == "##":
                pending = section == PENDING_SECTION
            elif pending and section.startswith("From "):
                section = section[len("From "):]
            continue
        if section in LABELED_SECTIONS and line.startswith("- ["):
            links = LINK_RE.findall(line)
            out.append({"section": section, "pending": pending, "name": links[0][0], "url": links[0][1], "links": links,
                        "line": line.rstrip("\n")})
    return out


def repo_of(url):
    m = GH_RE.match(url)
    if not m:
        return None, None
    name = re.sub(r"\.git$", "", m.group(2))
    return f"{m.group(1)}/{name}", (m.group(4) or "").rstrip("/") or None


# ------------------------------------------------------------------ data sources
def gh_graphql(query):
    r = subprocess.run(["gh", "api", "graphql", "-f", f"query={query}"], capture_output=True, text=True)
    try:
        return json.loads(r.stdout).get("data") or {}
    except json.JSONDecodeError:
        return {}


def fetch_github(targets):
    """targets: {(repo, subpath)}. Returns {(repo, subpath): info}."""
    targets = sorted(targets, key=lambda t: (t[0], t[1] or ""))
    out = {}
    for i in range(0, len(targets), 25):
        batch = targets[i:i + 25]
        parts = []
        for j, (repo, sub) in enumerate(batch):
            owner, name = repo.split("/")
            hist = f'history(first:1, path:"{sub}"){{nodes{{committedDate}}}}' if sub else ""
            subpkg = f'sub: object(expression:"HEAD:{sub}/package.json"){{... on Blob{{text}}}}' if sub else ""
            parts.append(
                f'r{j}: repository(owner:"{owner}", name:"{name}") {{ nameWithOwner isArchived licenseInfo{{spdxId}} '
                f'defaultBranchRef{{target{{... on Commit{{committedDate {hist}}}}}}} '
                f'root: object(expression:"HEAD:package.json"){{... on Blob{{text}}}} {subpkg} '
                f'pk: object(expression:"HEAD:packages"){{... on Tree{{entries{{name type}}}}}} '
                f'pl: object(expression:"HEAD:plugins"){{... on Tree{{entries{{name type}}}}}} }}')
        data = gh_graphql("query{" + " ".join(parts) + "}")
        for j, t in enumerate(batch):
            out[t] = data.get(f"r{j}")
    # Monorepos without an emdash dependency at the root: read packages/* and plugins/* manifests
    follow = []
    for (repo, sub), info in out.items():
        if not info or sub or emdash_ranges(blob(info.get("root"))):
            continue
        for d in ("pk", "pl"):
            for e in ((info.get(d) or {}).get("entries") or [])[:15]:
                if e["type"] == "tree":
                    follow.append((repo, f'{"packages" if d == "pk" else "plugins"}/{e["name"]}'))
    for i in range(0, len(follow), 40):
        batch = follow[i:i + 40]
        by_repo = {}
        for repo, path in batch:
            by_repo.setdefault(repo, []).append(path)
        parts = []
        keys = []
        for k, (repo, paths) in enumerate(by_repo.items()):
            owner, name = repo.split("/")
            objs = " ".join(f'p{n}: object(expression:"HEAD:{p}/package.json"){{... on Blob{{text}}}}' for n, p in enumerate(paths))
            parts.append(f'r{k}: repository(owner:"{owner}", name:"{name}") {{ {objs} }}')
            keys.append(repo)
        data = gh_graphql("query{" + " ".join(parts) + "}")
        for k, repo in enumerate(keys):
            d = data.get(f"r{k}") or {}
            out[(repo, None)].setdefault("members", []).extend(blob(v) for v in d.values() if v)
    return out


def blob(obj):
    return (obj or {}).get("text")


LOCKSTEP = {}


def is_lockstep(pkg):
    """@emdash-cms packages versioned with EmDash itself (latest major >= 1)."""
    if pkg not in LOCKSTEP:
        try:
            latest = fetch_json(f"https://registry.npmjs.org/{pkg}/latest", timeout=15).get("version", "0")
            LOCKSTEP[pkg] = int(latest.split(".")[0]) >= 1
        except Exception:
            LOCKSTEP[pkg] = False
    return LOCKSTEP[pkg]


def emdash_ranges(pkg_json_text):
    """[(dep, range, field)] for emdash / lockstep @emdash-cms deps, runtime fields first."""
    if not pkg_json_text:
        return []
    try:
        pj = json.loads(pkg_json_text)
    except json.JSONDecodeError:
        return []
    found = []
    for field in ("peerDependencies", "dependencies", "devDependencies"):
        for dep, rng in (pj.get(field) or {}).items():
            if dep == "emdash" or (dep.startswith("@emdash-cms/") and is_lockstep(dep)):
                found.append((dep, rng, field))
    runtime = [f for f in found if f[2] != "devDependencies"]
    return runtime or found


def fetch_npm(pkg):
    try:
        doc = fetch_json(f"https://registry.npmjs.org/{pkg.replace('/', '%2F')}", timeout=20)
    except Exception:
        return None
    latest = (doc.get("dist-tags") or {}).get("latest")
    man = (doc.get("versions") or {}).get(latest, {})
    repo = man.get("repository") or doc.get("repository") or {}
    repo_url = repo.get("url") if isinstance(repo, dict) else repo
    return {"latest": latest, "published": (doc.get("time") or {}).get(latest, "")[:10],
            "manifest": json.dumps(man), "repo_url": repo_url or ""}


def fetch_registry_page(path):
    try:
        page = fetch_text(f"{REGISTRY_BASE}{path}", timeout=20)
    except Exception:
        return path, None
    # The "View source" button is the most reliable source link; the Details table is a fallback
    # Stay inside one <a>...</a>: an unbounded match can start at the page header's GitHub link and run to the button
    btn = re.search(r'<a\b[^>]*\bhref="https?://([^"]+)"[^>]*>(?:(?!</a>).)*?View source\s*</a>', page, flags=re.S)
    text = re.sub(r"<script.*?</script>|<style.*?</style>", " ", page, flags=re.S)
    text = html_lib.unescape(re.sub(r"<[^>]+>", " | ", text))
    text = re.sub(r"(\s*\|\s*)+", " | ", re.sub(r"\s+", " ", text))
    src = btn.group(1) if btn else None
    if not src:
        m = re.search(r"Source \| ([\w.-]+\.[a-z]{2,}/[\w./-]+)", text)
        src = m.group(1) if m else None
    lic = re.search(r"License \| ([\w.+-]+(?: [\w.+-]+)?) \|", text)
    hosts = []
    m = re.search(r"Allowed hosts(.*?)Details", text)
    if m:
        hosts = sorted(set(re.findall(r"\b([a-z0-9-]+(?:\.[a-z0-9-]+)+\.[a-z]{2,})\b", m.group(1))))
    return path, {"url": f"{REGISTRY_BASE}{path}".lower(), "source": src.rstrip("/") if src else None,
                  "license": lic.group(1) if lic else None, "hosts": hosts}


AGGREGATOR = "https://registry.emdashcms.com/xrpc/com.emdashcms.experimental.aggregator."


def aggregator(method, **params):
    q = urllib.parse.urlencode({k: v for k, v in params.items() if v is not None})
    return fetch_json(f"{AGGREGATOR}{method}?{q}", timeout=30)


def registry_candidates(readme_text, ignore):
    """Registry plugins not in the list that meet the "shipped and open" rule (CONTRIBUTING.md):
    a public GitHub repo (verified) and 2+ releases. Beta channels and ignored keys are skipped."""
    pkgs, cursor = [], None
    while True:
        page = aggregator("searchPackages", q="", limit=100, cursor=cursor)
        pkgs += page.get("packages", [])
        cursor = page.get("cursor")
        if not cursor or not page.get("packages"):
            break
    low = readme_text.lower()
    listed = set(re.findall(r"https://plugins\.emdashcms\.com/plugins/(@[^/\s)]+/[^/\s)#?]+)", low))
    listed_repos = set(re.findall(r"https://github\.com/([\w.-]+/[\w.-]+)", low))
    repo_of_pkg = {}
    for p in pkgs:
        ext = ((p.get("profile") or {}).get("extensions") or {}).get("com.emdashcms.experimental.package.profileExtension") or {}
        m = re.match(r"https://github\.com/([\w.-]+)/([\w.-]+?)(?:\.git)?/?$", (ext.get("repository") or "").strip())
        repo_of_pkg[id(p)] = f"{m.group(1)}/{m.group(2)}" if m else None
    shared = {}
    for r in repo_of_pkg.values():
        if r:
            shared[r.lower()] = shared.get(r.lower(), 0) + 1
    pre = []
    for p in pkgs:
        prof = p.get("profile") or {}
        key = f"@{p.get('handle')}/{p['slug']}".lower()
        name = prof.get("name") or p["slug"]
        repo = repo_of_pkg[id(p)]
        if key in listed or key in ignore or "(beta)" in name.lower() or p["slug"].endswith("-beta") or not repo:
            continue
        if repo.lower() in listed_repos and shared[repo.lower()] == 1:  # listed through its own repository
            continue
        pre.append({"key": key, "name": name, "url": f"{REGISTRY_BASE}/plugins/{key}", "repo": repo,
                    "description": prof.get("description") or "", "did": p["did"], "slug": p["slug"]})

    def count_releases(c):
        try:
            return len(aggregator("listReleases", did=c["did"], package=c["slug"], limit=100).get("releases", []))
        except Exception:
            return 0
    with ThreadPoolExecutor(8) as pool:
        for c, n in zip(pre, pool.map(count_releases, pre)):
            c["releases"] = n
    pre = [c for c in pre if c["releases"] >= 2]
    alive = set()
    repos = sorted({c["repo"] for c in pre})
    for i in range(0, len(repos), 40):
        batch = repos[i:i + 40]
        parts = [f'r{j}: repository(owner:"{r.split("/")[0]}", name:"{r.split("/")[1]}") {{ nameWithOwner isArchived }}' for j, r in enumerate(batch)]
        data = gh_graphql("query{" + " ".join(parts) + "}")
        alive |= {r for j, r in enumerate(batch) if data.get(f"r{j}") and not data[f"r{j}"].get("isArchived")}
    return sorted((c for c in pre if c["repo"] in alive), key=lambda c: c["name"].lower())


# ------------------------------------------------------------------ main
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--readme", default="README.md")
    ap.add_argument("--out", default="health-report.md", help="full report (Markdown)")
    ap.add_argument("--json", default="health.json", help="proposed labels, read by apply_labels.py")
    ap.add_argument("--attention", default="attention.md", help="written only when something needs a person")
    ap.add_argument("--ignore", default=".github/health-ignore.txt", help="registry keys never to suggest or match to an entry (one per line, # comments)")
    args = ap.parse_args()

    entries = parse_entries(args.readme)
    ignore = set()
    if os.path.exists(args.ignore):
        ignore = {l.split("#")[0].strip().lower() for l in open(args.ignore, encoding="utf-8")} - {""}
    candidates = registry_candidates(open(args.readme, encoding="utf-8").read(), ignore)
    print(f"{len(candidates)} registry plugins newly meet the listing rule", file=sys.stderr)
    print(f"{len(entries)} entries in labeled sections", file=sys.stderr)

    paths = crawl_registry_paths()
    with ThreadPoolExecutor(12) as pool:
        reg = {p.lower(): info for p, info in pool.map(fetch_registry_page, paths) if info}
    reg_by_url = {info["url"]: info for info in reg.values()}
    reg_by_repo = {}
    for info in reg.values():
        if info["url"].split("/plugins/", 1)[-1] in ignore:
            continue  # ignored listings, such as a stub that points to a native plugin, never match an entry
        if info["source"] and info["source"].startswith("github.com/"):
            reg_by_repo.setdefault(info["source"][len("github.com/"):].lower(), []).append(info)
    print(f"{len(reg)} registry plugins", file=sys.stderr)

    targets, npm_pkgs = set(), set()
    for e in entries:
        e["registry"] = [u.lower().rstrip("/") for _, u in e["links"] if u.lower().startswith(REGISTRY_BASE + "/plugins/@")]
        e["npm"] = [re.sub(r"^https://www\.npmjs\.com/package/", "", u) for _, u in e["links"] if "npmjs.com/package/" in u]
        main_repo, main_sub = repo_of(e["url"])
        cand = [(main_repo, main_sub)] if main_repo else []
        if not cand:
            for text, u in e["links"][1:]:
                if text.lower() in ("source", "source code", "github") and repo_of(u)[0]:
                    cand = [repo_of(u)]
                    break
        if not cand:  # source repo named on the entry's registry page (main link first)
            for u in sorted(e["registry"], key=lambda u: u != e["url"].lower().rstrip("/")):
                src = (reg_by_url.get(u) or {}).get("source") or ""
                if src.startswith("github.com/"):
                    cand = [repo_of("https://" + src)]
                    e["repo_found"] = "registry page"
                    break
        e["repo"], e["subpath"] = cand[0] if cand else (None, None)
        # Other forges, or a GitHub account page (e.g. a publisher whose plugins each have their own repo)
        e["other_source"] = any(re.match(r"https://(gitlab\.com|codeberg\.org|bitbucket\.org)/", u) for _, u in e["links"]) \
            or bool(re.match(r"^https://github\.com/[\w.-]+/?$", e["url"]))
        npm_pkgs.update(e["npm"])

    with ThreadPoolExecutor(8) as pool:
        npm = dict(zip(sorted(npm_pkgs), pool.map(fetch_npm, sorted(npm_pkgs))))
    for e in entries:
        if not e["repo"]:  # repository field in npm metadata
            for p in e["npm"]:
                m = re.search(r"github\.com[/:]([\w.-]+/[\w.-]+?)(\.git)?/?$", (npm.get(p) or {}).get("repo_url") or "")
                if m:
                    e["repo"], e["subpath"], e["repo_found"] = m.group(1), None, "npm metadata"
                    break
        if e["repo"]:
            targets.add((e["repo"], e["subpath"]))
    gh = fetch_github(targets)
    cutoff = TODAY - dt.timedelta(days=INACTIVE_DAYS)

    results, attention, notices, ranges_seen = [], [], [], set()  # attention: actionable in the list; notices: FYI only
    for e in entries:
        labels, evidence, notes = [], [], []
        info = gh.get((e["repo"], e["subpath"])) if e["repo"] else None
        # --- registry / Admin install
        listed = [u for u in e["registry"] if u in reg_by_url]
        for u in e["registry"]:
            if u not in reg_by_url:
                attention.append((e, f"registry link no longer in the catalog: {u}"))
        if not listed and e["repo"] and not e["subpath"]:
            matches = reg_by_repo.get(e["repo"].lower(), [])
            if len(matches) == 1:
                listed = [matches[0]["url"]]
                notes.append("registry link can be added")
        if listed:
            labels.append("Admin install")
            evidence.append("on registry")
        # --- repo health
        if e["repo"] and info is None:
            if e.get("repo_found"):  # the publisher's own metadata points at a missing repo; nothing to fix in the list
                notices.append((e, f"its {e['repo_found']} links a missing or private repo ({e['repo']}); treated as no source"))
            else:
                attention.append((e, f"GitHub repo not found or private: {e['repo']}"))
                continue  # a broken link, not closed source: leave its labels alone until a person fixes or removes it
        elif e.get("repo_found"):
            notes.append(f"source on {e['repo_found']}, add link: https://github.com/{e['repo']}")
        if info:
            if info.get("isArchived"):
                attention.append((e, "repo is archived (remove, per lifecycle rule)"))
            if info["nameWithOwner"].lower() != e["repo"].lower():
                attention.append((e, f"repo moved to {info['nameWithOwner']}: update the link"))
        # --- Pre-1.0
        manifests = []
        if info:
            if e["subpath"]:
                manifests.append(blob(info.get("sub")))
            else:
                manifests.append(blob(info.get("root")))
                if not emdash_ranges(manifests[0]):
                    manifests += info.get("members") or []
        for p in e["npm"]:
            if npm.get(p):
                manifests.append(npm[p]["manifest"])
        found = [r for m in manifests for r in emdash_ranges(m)]
        verdicts = [admits_v1(r[1]) for r in found]
        ranges_seen.update(r[1] for r in found)
        if found:
            shown = sorted({f"{d} {r} ({f})" for d, r, f in found})[:2]
            if verdicts and all(v is False for v in verdicts):
                if listed:
                    attention.append((e, f"on the registry but package.json says 0.x only ({'; '.join(shown)}); check by hand"))
                    evidence.append("declares " + "; ".join(shown))
                else:
                    labels.append("Pre-1.0")
                    evidence.append("declares " + "; ".join(shown))
            else:
                evidence.append("1.x OK: " + "; ".join(shown))
        # --- Inactive
        last = None
        if info and info.get("defaultBranchRef"):
            t = info["defaultBranchRef"]["target"]
            nodes = (t.get("history") or {}).get("nodes") if e["subpath"] else None
            last = (nodes[0]["committedDate"] if nodes else t.get("committedDate") or "")[:10]
        elif e["npm"] and npm.get(e["npm"][0]):
            last = npm[e["npm"][0]]["published"]
        if last:
            evidence.append(f"last change {last}")
            if dt.date.fromisoformat(last) < cutoff and not listed:
                labels.append("Inactive")
        # --- Closed source
        has_source = (bool(e["repo"]) and info is not None) or e["other_source"]
        if not has_source:
            # Code shipped through the registry or npm under a stated license is public, just without a repo
            lic = next((reg_by_url[u]["license"] for u in listed if reg_by_url[u].get("license")), None)
            for p in e["npm"]:
                if not lic and npm.get(p):
                    l = json.loads(npm[p]["manifest"]).get("license")
                    lic = l if isinstance(l, str) else None
            if lic and lic.upper() not in ("UNLICENSED", "PROPRIETARY") and not lic.upper().startswith("SEE LICENSE"):
                evidence.append(f"no source repo; published under {lic}")
            else:
                labels.append("Closed source")
                evidence.append("no source repo and no open license found")
        # --- External account hints (manual)
        hosts = sorted({h for u in listed for h in reg_by_url[u]["hosts"]} if listed else set())
        named = [s for s in SERVICES if re.search(rf"(?<![\w.]){re.escape(s)}(?![\w])", e["line"], re.I)]
        paid_hint = ", ".join(named + [f"host {h}" for h in hosts if not any(n.lower() in h for n in named)])
        results.append({"section": e["section"], "pending": e["pending"], "name": e["name"], "url": e["url"], "labels": labels,
                        "evidence": evidence, "notes": notes, "paid_service_hint": paid_hint,
                        "registry_url": listed[0] if listed else None})

    # ------------------------------------------------------------------ report
    json.dump({"generated": TODAY.isoformat(), "entries": results,
               "attention": [{"name": e["name"], "url": e["url"], "issue": msg} for e, msg in attention],
               "notices": [{"name": e["name"], "url": e["url"], "issue": msg} for e, msg in notices],
               "registry_candidates": candidates,
               "ranges_seen": sorted(ranges_seen)}, open(args.json, "w"), indent=1)
    counts = {}
    for r in results:
        for l in r["labels"]:
            counts[l] = counts.get(l, 0) + 1
    md = [f"# Proposed labels ({TODAY.isoformat()})", "",
          "Generated by `.github/scripts/health.py`.", "",
          f"Entries checked: {len(results)} (software sections only; docs, article, and showcase sections are not labeled).", ""]
    md += [f"- **{k}**: {v}" for k, v in sorted(counts.items())]
    md += [f"- **No label**: {sum(1 for r in results if not r['labels'])}", "",
           "## Needs attention", ""]
    md += [f"- {e['name']}: {msg}" for e, msg in attention] or ["- Nothing."]
    md += ["", "## Registry plugins that meet the listing rule", ""]
    md += [f"- [{c['name']}]({c['url']}) ({c['releases']} releases, https://github.com/{c['repo']}): {c['description']}" for c in candidates] or ["- None."]
    md += ["", "## For information", ""]
    md += [f"- {e['name']}: {msg}" for e, msg in notices] or ["- Nothing."]
    md += ["", "## Proposed labels by section", "",
           "*External account hint* lists services named in the entry and hosts a registry plugin may contact. It is for a manual call, not a label.", ""]
    sec = None
    for r in results:
        title = f"{r['section']} (in {PENDING_SECTION})" if r["pending"] else r["section"]
        if title != sec:
            sec = title
            md += ["", f"### {sec}", "", "| Entry | Labels | Evidence | Notes | External account hint |", "| --- | --- | --- | --- | --- |"]
        cell = lambda s: s.replace("|", "/")
        md.append(f"| {cell(r['name'])} | {', '.join(r['labels']) or '-'} | {cell('; '.join(r['evidence']))} | "
                  f"{cell('; '.join(r['notes']))} | {cell(r['paid_service_hint'])} |")
    open(args.out, "w", encoding="utf-8").write("\n".join(md) + "\n")
    if attention or candidates:
        lines = [f"The {TODAY.isoformat()} health check found things that need a person.", ""]
        if attention:
            lines += ["**Entries to fix**", ""] + [f"- [{e['name']}]({e['url']}): {msg}" for e, msg in attention] + [""]
        if candidates:
            lines += ["**Registry plugins that now meet the listing rule** (public repo + 2+ releases). Add each one to its section, "
                      "or add its key to `.github/health-ignore.txt` to stop suggesting it.", ""]
            lines += [f"- [{c['name']}]({c['url']}) `{c['key']}` ({c['releases']} releases, [source](https://github.com/{c['repo']})): "
                      f"{c['description']}" for c in candidates]
        open(args.attention, "w", encoding="utf-8").write("\n".join(lines) + "\n")
    print(json.dumps(counts), f"attention={len(attention)}", f"candidates={len(candidates)}", file=sys.stderr)


if __name__ == "__main__":
    main()
