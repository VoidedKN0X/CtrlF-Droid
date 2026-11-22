"""Build the CtrlF-Droid website into _site/ next to the generated F-Droid repo.

Usage: python scripts/build_site.py <FINGERPRINT> [<releases.jsonl>]

Reads repo/index-v1.json (written and signed by `fdroid update`), the listings in
metadata/, and the release records add_apk.py wrote while checking the APKs.
Writes:
  index.html            add the repo, why to trust it, every app, when it was last updated
  apps/<package>.html   one page per app: description, screenshots, permissions and
                        every version in the repo (the latest and the rollback copies)
  verify.html           every APK with its SHA-256, signing certificate, release and
                        build attestation, and how to check them yourself
  feed.xml              Atom feed with every version in the repo, newest first
  repo/                 the signed F-Droid repo itself
Everything shown about an APK (hash, size, signer, permissions) comes from the
signed index. If a release record disagrees with the index about an APK's
SHA-256, the build stops and nothing is published.
"""
import html
import json
import re
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import quote

import qrcode
import qrcode.image.svg
import yaml

from listing import DEFAULT_LOCALE, read_text
from permissions import ASK, GROUP_TITLES, INSTALL, SPECIAL, has_internet, summarize

ROOT = Path(__file__).resolve().parent.parent
REPO = ROOT / "repo"
SITE = ROOT / "_site"
SITE_URL = "https://voidedkn0x.github.io/CtrlF-Droid/"
REPO_URL = SITE_URL + "repo"
SAFE_FILE_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]*$")
SHA256_RE = re.compile(r"^[0-9a-f]{64}$")
REPO_NAME_RE = re.compile(r"^[A-Za-z0-9-]+/[A-Za-z0-9._-]+$")

if len(sys.argv) not in (2, 3):
    raise SystemExit(__doc__)
fingerprint = sys.argv[1].replace(":", "").strip().upper()
if not re.fullmatch(r"[0-9A-F]{64}", fingerprint):
    raise SystemExit("Expected the repo's SHA-256 signing fingerprint as the argument")
add_https = f"{REPO_URL}?fingerprint={fingerprint}"
add_app = add_https.replace("https://", "fdroidrepos://", 1)
e = html.escape


def load_records(path):
    """(package, versionCode) -> the release record add_apk.py wrote for that APK."""
    records = {}
    if not path:
        return records
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        r = json.loads(line)
        records[(r["package"], int(r["versionCode"]))] = r
    return records


def when(ms_or_iso):
    """A datetime in UTC from index milliseconds or a GitHub ISO date, or None."""
    if isinstance(ms_or_iso, (int, float)) and ms_or_iso > 0:
        return datetime.fromtimestamp(ms_or_iso / 1000, tz=timezone.utc)
    if isinstance(ms_or_iso, str) and ms_or_iso:
        try:
            return datetime.strptime(ms_or_iso, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
        except ValueError:
            return None
    return None


def day(d):
    return f"{d.day} {d:%b %Y}" if d else "unknown date"


def stamp(d):
    return f"{d.day} {d:%b %Y, %H:%M} UTC" if d else "unknown"


def size(n):
    return f"{n / 1024 / 1024:.1f} MB" if isinstance(n, int) else ""


def description_html(text):
    """F-Droid's plain listing text: paragraphs, and lists of lines starting with '* '."""
    out = []
    for block in re.split(r"\n\s*\n", (text or "").strip()):
        lines = [line.rstrip() for line in block.splitlines() if line.strip()]
        if lines and all(line.startswith("* ") for line in lines):
            out.append("<ul>" + "".join(f"<li>{e(line[2:])}</li>" for line in lines) + "</ul>")
        elif lines:
            out.append(f"<p>{'<br>'.join(e(line) for line in lines)}</p>")
    return "\n".join(out)


STYLE = """
:root { --bg:#f6f4fb; --fg:#1b1530; --muted:#5d5675; --card:#fff; --line:#e4dff2; --accent:#6b45f2; --accent-fg:#fff; }
@media (prefers-color-scheme: dark) {
  :root { --bg:#0f0c19; --fg:#ece8f8; --muted:#a39cbd; --card:#191428; --line:#2a2340; --accent:#8f70ff; --accent-fg:#0f0c19; }
}
* { box-sizing:border-box; }
body { margin:0; background:var(--bg); color:var(--fg); font:16px/1.5 system-ui, -apple-system, "Segoe UI", Roboto, sans-serif; }
main { max-width:880px; margin:0 auto; padding:40px 16px 64px; }
header { display:flex; gap:20px; align-items:center; }
header img { width:72px; height:72px; border-radius:18px; }
h1 { margin:0; font-size:2rem; }
.lead { color:var(--muted); margin:4px 0 0; }
.updated { color:var(--muted); font-size:.9rem; margin:6px 0 0; }
nav.top { display:flex; flex-wrap:wrap; gap:6px 16px; margin:20px 0 16px; font-size:.95rem; }
.add { display:grid; grid-template-columns:1fr auto; gap:24px; align-items:center; background:var(--card); border:1px solid var(--line); border-radius:20px; padding:24px; margin:32px 0; }
.add h2 { margin:0 0 8px; font-size:1.2rem; }
.add ol { margin:0 0 16px; padding-left:20px; color:var(--muted); }
.btn { display:inline-block; background:var(--accent); color:var(--accent-fg); text-decoration:none; font-weight:600; padding:12px 20px; border-radius:999px; }
.qr { background:#fff; border-radius:12px; padding:8px; width:180px; }
.qr svg { display:block; width:100%; height:auto; }
code { font-size:.8rem; word-break:break-all; color:var(--muted); }
.help { color:var(--muted); font-size:.9rem; margin:16px 0 4px; }
.box { background:var(--card); border:1px solid var(--line); border-radius:20px; padding:24px; margin:0 0 24px; }
.box h2 { margin:0 0 8px; font-size:1.2rem; }
.box h3 { margin:16px 0 4px; font-size:1rem; }
.box ul { margin:0; padding-left:20px; color:var(--muted); }
.box li { margin:6px 0; }
.box p { color:var(--muted); margin:8px 0; }
.box strong { color:var(--fg); }
a { color:var(--accent); }
.grid { display:grid; grid-template-columns:repeat(auto-fill, minmax(260px, 1fr)); gap:12px; }
.card { display:flex; gap:14px; align-items:center; background:var(--card); border:1px solid var(--line); border-radius:16px; padding:14px; color:inherit; text-decoration:none; }
.card:hover { border-color:var(--accent); }
.card img, .ph { border-radius:14px; flex:none; }
.ph { width:56px; height:56px; display:grid; place-items:center; background:var(--accent); color:var(--accent-fg); font-weight:700; font-size:1.4rem; }
h2.apps { display:flex; align-items:center; gap:10px; }
h2.apps .count { background:var(--accent); color:var(--accent-fg); font-size:.85rem; font-weight:600; padding:2px 10px; border-radius:999px; }
.card h3 { margin:0; font-size:1rem; }
.card h3 span, .card small { font-weight:400; color:var(--muted); font-size:.85rem; }
.card p { margin:2px 0 0; color:var(--muted); font-size:.9rem; }
.shots { display:flex; gap:12px; overflow-x:auto; padding-bottom:8px; }
.shots img { height:420px; max-width:none; border-radius:12px; border:1px solid var(--line); }
.tag { display:inline-block; font-size:.8rem; padding:1px 8px; border-radius:999px; border:1px solid var(--line); color:var(--muted); margin-left:6px; }
table { width:100%; border-collapse:collapse; font-size:.85rem; }
th, td { text-align:left; vertical-align:top; padding:8px 6px; border-top:1px solid var(--line); }
th { color:var(--muted); font-weight:600; }
td code { font-size:.75rem; }
.versions td:first-child { white-space:nowrap; }
footer { margin-top:40px; color:var(--muted); font-size:.9rem; }
@media (max-width:600px) { .add { grid-template-columns:1fr; } .qr { width:160px; } .shots img { height:320px; } }
"""


def page(title, body, depth=0, description=""):
    up = "../" * depth
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
{f'<meta name="description" content="{e(description)}">' if description else ''}
<link rel="icon" href="{up}ctrlf-droid.png">
<link rel="stylesheet" href="{up}style.css">
<link rel="alternate" type="application/atom+xml" title="CtrlF-Droid: new versions" href="{up}feed.xml">
</head>
<body>
<main>
{body}
  <footer>
    Made by VKNXWorks · <a href="https://github.com/sponsors/VoidedKN0X">Support on GitHub Sponsors</a> ·
    <a href="https://github.com/VoidedKN0X/CtrlF-Droid">Repo source</a> ·
    <a href="{up}verify.html">Verify the APKs</a> · <a href="{up}feed.xml">Feed of new versions</a>
  </footer>
</main>
</body>
</html>
"""


# --- Read everything --------------------------------------------------------

if SITE.exists():
    shutil.rmtree(SITE)
SITE.mkdir()
(SITE / "apps").mkdir()

index = json.loads((REPO / "index-v1.json").read_text(encoding="utf-8"))
packages = index.get("packages", {})
app_entries = {a["packageName"]: a for a in index.get("apps", [])}
signed_at = when(index.get("repo", {}).get("timestamp"))
mirrors = [m for m in index.get("repo", {}).get("mirrors", []) if isinstance(m, str)]
records = load_records(sys.argv[2] if len(sys.argv) == 3 else None)

apps = []
for meta_file in sorted((ROOT / "metadata").glob("*.yml")):
    pkg = meta_file.stem
    if pkg not in packages or not packages[pkg]:
        continue
    meta = yaml.safe_load(meta_file.read_text(encoding="utf-8"))
    source = str(meta.get("SourceCode", ""))
    if not source.startswith("https://"):
        raise SystemExit(f"{meta_file.name}: SourceCode must be an https:// link")
    versions = []
    for v in sorted(packages[pkg], key=lambda p: p.get("versionCode", 0), reverse=True):
        code = int(v.get("versionCode", 0))
        sha = str(v.get("hash", "")).lower()
        if v.get("hashType") != "sha256" or not SHA256_RE.match(sha):
            raise SystemExit(f"{pkg} {code}: the index has no SHA-256 for this APK")
        apk_name = str(v.get("apkName", ""))
        if not SAFE_FILE_RE.match(apk_name):
            raise SystemExit(f"{pkg} {code}: unexpected APK file name {apk_name!r} in the index")
        record = records.get((pkg, code), {})
        if record and record.get("sha256") != sha:
            raise SystemExit(
                f"{pkg} {code}: the signed index says SHA-256 {sha}, but the checked download "
                f"was {record.get('sha256')}. Not publishing."
            )
        repo_name = record.get("repo") if REPO_NAME_RE.match(str(record.get("repo", ""))) else None
        tag = record.get("tag")
        versions.append({
            "code": code,
            "name": str(v.get("versionName", "")),
            "sha256": sha,
            "size": v.get("size"),
            "apk": apk_name,
            "signer": str(v.get("signer", "")).lower(),
            "date": when(record.get("published")) or when(v.get("added")),
            "release_url": f"https://github.com/{repo_name}/releases/tag/{quote(tag)}" if repo_name and tag else None,
            "attest_url": f"https://github.com/{repo_name}/attestations" if repo_name else None,
            "repo": repo_name,
            "asset": record.get("asset"),
            "min_sdk": int(v.get("minSdkVersion", 1) or 1),
            "permissions": list(v.get("uses-permission") or []) + list(v.get("uses-permission-sdk-23") or []),
        })
    localized = app_entries.get(pkg, {}).get("localized", {})
    shots = [
        f for f in localized.get(DEFAULT_LOCALE, {}).get("phoneScreenshots", [])
        if isinstance(f, str) and SAFE_FILE_RE.match(f)
    ]
    apps.append({
        "pkg": pkg,
        "name": str(meta["Name"]),
        "summary": read_text(ROOT, pkg, DEFAULT_LOCALE, "summary") or "",
        "description": read_text(ROOT, pkg, DEFAULT_LOCALE, "description") or "",
        "languages": sorted(localized),
        "source": source,
        "issues": str(meta.get("IssueTracker", "")),
        "changelog": str(meta.get("Changelog", "")),
        "versions": versions,
        "shots": shots,
    })


def icon_path(pkg):
    """Store icon from metadata/<pkg>/en-US/icon.png (rendered by render-icons.yml), or the index's."""
    src = ROOT / "metadata" / pkg / DEFAULT_LOCALE / "icon.png"
    if src.exists():
        (SITE / "app-icons").mkdir(parents=True, exist_ok=True)
        shutil.copy(src, SITE / "app-icons" / f"{pkg}.png")
        return f"app-icons/{pkg}.png"
    name = app_entries.get(pkg, {}).get("icon")
    if not name:
        return None
    for folder in ("icons-640", "icons-480", "icons-320", "icons"):
        if (REPO / folder / name).exists():
            return f"repo/{folder}/{name}"
    return None


def icon_html(app, up=""):
    icon = icon_path(app["pkg"])
    if icon:
        return f'<img src="{e(up + icon)}" alt="" width="56" height="56">'
    return f'<div class="ph">{e(app["name"][:1])}</div>'


newest = max(
    ((v["date"], a, v) for a in apps for v in a["versions"] if v["date"]),
    key=lambda t: t[0], default=None,
)
newest_html = (
    f'Last app update: <a href="apps/{e(newest[1]["pkg"])}.html">{e(newest[1]["name"])} '
    f'{e(newest[2]["name"])}</a>, {e(day(newest[0]))}. '
    if newest else ""
)
updated_line = f'<p class="updated">{newest_html}Repo checked and signed {e(stamp(signed_at))}.</p>'


# --- App pages --------------------------------------------------------------

def permissions_html(app):
    latest = app["versions"][0]
    groups, internal = summarize(app["pkg"], latest["permissions"], latest["min_sdk"])
    parts = []
    if not has_internet(latest["permissions"]):
        parts.append("<p><strong>No internet access.</strong> This app can't connect to anything on the internet or your network.</p>")
    for group in (ASK, SPECIAL, INSTALL):
        items = groups[group]
        if items:
            parts.append(f"<h3>{e(GROUP_TITLES[group])}</h3><ul>" + "".join(
                f'<li>{e(label)} <code>{e(name)}</code></li>' for label, name in items) + "</ul>")
    if not any(groups.values()):
        parts.append("<p>No Android permissions at all.</p>")
    if internal:
        parts.append(f"<p>Plus {internal} internal permission{'s' if internal > 1 else ''} that only this app itself uses.</p>")
    return (
        '<section class="box"><h2>Permissions</h2>'
        f'<p>What version {e(latest["name"])} may use, read from the app itself when it was added to the repo. '
        "Your store app shows the same list before you install or update.</p>"
        + "".join(parts) + "</section>"
    )


def versions_html(app, up):
    rows = []
    for i, v in enumerate(app["versions"]):
        label = "latest" if i == 0 else "rollback"
        links = [f'<a href="{e(up)}repo/{e(v["apk"])}">APK</a>']
        if v["release_url"]:
            links.append(f'<a href="{e(v["release_url"])}">release</a>')
        if v["attest_url"]:
            links.append(f'<a href="{e(v["attest_url"])}">attestations</a>')
        rows.append(
            f'<tr><td>{e(v["name"])}<span class="tag">{label}</span><br><small>code {v["code"]}</small></td>'
            f'<td>{e(day(v["date"]))}<br><small>{e(size(v["size"]))}</small></td>'
            f'<td><code>{e(v["sha256"])}</code></td><td>{" · ".join(links)}</td></tr>'
        )
    return (
        '<section class="box versions"><h2>Versions in this repo</h2>'
        "<p>The latest version and up to two before it, so you can go back if an update causes trouble. "
        "In your store app, open the app and choose an older version under <strong>Versions</strong>. "
        "Android only installs an older version after you uninstall the newer one, which deletes the app's data, "
        "so make a backup first if the app has one.</p>"
        "<table><tr><th>Version</th><th>Released</th><th>SHA-256</th><th>Links</th></tr>"
        + "".join(rows) + "</table>"
        f'<p>Signed with the certificate <code>{e(app["versions"][0]["signer"])}</code>. '
        f'How to check: <a href="{e(up)}verify.html">Verify the APKs</a>.</p></section>'
    )


for app in apps:
    up = "../"
    latest = app["versions"][0]
    shots = ""
    if app["shots"]:
        shots = '<section class="box"><h2>Screenshots</h2><div class="shots">' + "".join(
            f'<img src="{up}repo/{e(app["pkg"])}/{DEFAULT_LOCALE}/phoneScreenshots/{e(f)}" alt="Screenshot {n}" loading="lazy">'
            for n, f in enumerate(app["shots"], 1)
        ) + "</div></section>"
    languages = ", ".join({"en-US": "English", "nl": "Dutch", "fr": "French", "de": "German"}.get(lang, lang) for lang in app["languages"])
    links = [f'<a href="{e(app["source"])}">Source code</a>']
    if app["changelog"].startswith("https://"):
        links.append(f'<a href="{e(app["changelog"])}">Releases and changelog</a>')
    if app["issues"].startswith("https://"):
        links.append(f'<a href="{e(app["issues"])}">Report a problem</a>')
    body = f"""
  <header>
    {icon_html(app, up)}
    <div>
      <h1>{e(app['name'])}</h1>
      <p class="lead">{e(app['summary'])}</p>
      <p class="updated">Version {e(latest['name'])}, released {e(day(latest['date']))}. Listing in {e(languages or 'English')}.</p>
    </div>
  </header>
  <nav class="top"><a href="{up}index.html">All apps</a> {' '.join(links)}</nav>
  <p class="help">Install it from your F-Droid store app after <a href="{up}index.html">adding the CtrlF-Droid repo</a>.</p>
  {shots}
  <section class="box"><h2>About</h2>{description_html(app['description'])}</section>
  {permissions_html(app)}
  {versions_html(app, up)}
"""
    (SITE / "apps" / f"{app['pkg']}.html").write_text(
        page(f"{app['name']} · CtrlF-Droid", body, depth=1, description=app["summary"]), encoding="utf-8")


# --- Landing page -----------------------------------------------------------

cards = []
for app in apps:
    latest = app["versions"][0]
    cards.append(f"""
      <a class="card" href="apps/{e(app['pkg'])}.html">
        {icon_html(app)}
        <div>
          <h3>{e(app['name'])} <span>{e(latest['name'])}</span></h3>
          <p>{e(app['summary'])}</p>
          <small>Updated {e(day(latest['date']))}</small>
        </div>
      </a>""")

qr = qrcode.make(add_https, image_factory=qrcode.image.svg.SvgPathImage, box_size=10, border=2)
qr_svg = qr.to_string(encoding="unicode")

landing = f"""
  <header>
    <img src="ctrlf-droid.png" alt="CtrlF-Droid">
    <div>
      <h1>CtrlF-Droid</h1>
      <p class="lead">The VKNXWorks Ctrl series in one F-Droid repo. Free, open source, updated automatically.</p>
      {updated_line}
    </div>
  </header>

  <section class="add">
    <div>
      <h2>Add the repo</h2>
      <ol>
        <li>Install <a href="https://f-droid.org">F-Droid</a>, Droid-ify or Neo Store.</li>
        <li>On your phone, tap the button. Or scan the QR code from the app's repo settings.</li>
        <li>All Ctrl apps appear in your store, with automatic updates.</li>
      </ol>
      <a class="btn" href="{e(add_app)}">Add to F-Droid</a>
      <p class="help">Nothing happens when you tap the button? In your store app, open <strong>Settings › Repositories</strong>, tap <strong>+</strong> and paste this address:</p>
      <p><code>{e(add_https)}</code></p>
    </div>
    <div class="qr">{qr_svg}</div>
  </section>

  <section class="box">
    <h2>Why you can trust these apps</h2>
    <ul>
      <li><strong>Open source.</strong> Every Ctrl app's full code is public on GitHub under the GPL-3.0 licence. Tap an app below for its page, with a link to the code.</li>
      <li><strong>Built in the open.</strong> Each release is built from that public code by GitHub Actions, not on a personal computer, with a signed build attestation.</li>
      <li><strong>Checked before it's published.</strong> Every app is pinned to its own release signing key. An APK signed by any other key is refused, and nothing is published. Android also refuses updates signed with a different key. <a href="verify.html">Check the hashes and attestations yourself</a>.</li>
      <li><strong>Signed repo.</strong> This repo's index is signed. Your store app checks it against this fingerprint:<br><code>{e(fingerprint)}</code></li>
      <li><strong>Google-free and telemetry-free.</strong> No Google services, no analytics, no crash reporting, no tracking. The apps for your own servers only talk to the servers you add (LijnCtrl talks to De Lijn's API with your own key). The offline apps have no internet permission at all. The apps for your own devices (Tapo plugs, Canon cameras, Cardo intercoms, JBL audio) only talk to those devices, on your network or over Bluetooth, apart from one anonymous firmware check where an app's page says so. MapsCtrl only goes online for the map, routing and elevation downloads you choose and, when you pick Transit, for public transport routes from Transitous. Apps with push notifications use your own ntfy server. Each app's page lists its permissions.</li>
      <li><strong>Honest about how they're made.</strong> The Ctrl series is a one-person project by VoidedKN0X. Much of the code is written with the help of AI (Claude, by Anthropic); I decide what each app does, review the changes and use the apps myself. Found a security problem? Each app's repo has a <em>Security</em> tab to report it privately.</li>
    </ul>
  </section>

  <h2 class="apps">Apps <span class="count">{len(cards)}</span></h2>
  <p class="help">Listings are in English, Dutch, French and German; your store app shows your phone's language. Each app keeps its two previous versions for rollback. New versions: <a href="feed.xml">feed</a>.</p>
  <div class="grid">{''.join(cards)}
  </div>
"""


# --- Verification page ------------------------------------------------------

rows = []
for app in apps:
    for i, v in enumerate(app["versions"]):
        cmd = f"gh attestation verify {v['asset']} -R {v['repo']}" if v["repo"] and v["asset"] else ""
        links = [f'<a href="repo/{e(v["apk"])}">APK</a>']
        if v["release_url"]:
            links.append(f'<a href="{e(v["release_url"])}">release</a>')
        if v["attest_url"]:
            links.append(f'<a href="{e(v["attest_url"])}">attestations</a>')
        rows.append(
            f'<tr><td><a href="apps/{e(app["pkg"])}.html">{e(app["name"])}</a> {e(v["name"])}'
            f'{"" if i == 0 else "<span class=tag>rollback</span>"}<br><small>{e(day(v["date"]))}</small></td>'
            f'<td><code>{e(v["sha256"])}</code><br><small>signer</small> <code>{e(v["signer"])}</code>'
            f'{f"<br><code>{e(cmd)}</code>" if cmd else ""}</td>'
            f'<td>{" · ".join(links)}</td></tr>'
        )
mirror_html = (
    "<p>The repo is also served from these mirrors (the same signed files; your store app uses them when this site can't be reached):</p><ul>"
    + "".join(f"<li><code>{e(m)}</code></li>" for m in mirrors) + "</ul>"
    if mirrors else ""
)
verify = f"""
  <header>
    <img src="ctrlf-droid.png" alt="CtrlF-Droid">
    <div>
      <h1>Verify the APKs</h1>
      <p class="lead">Every APK in the repo, with what you need to check it yourself.</p>
      {updated_line}
    </div>
  </header>
  <nav class="top"><a href="index.html">All apps</a></nav>

  <section class="box">
    <h2>What your store app already checks</h2>
    <p>The repo index is signed with the CtrlF-Droid key. F-Droid, Droid-ify and Neo Store check that signature against the fingerprint in the repo address, and check every APK they download against the SHA-256 in that signed index:</p>
    <p><code>{e(fingerprint)}</code></p>
    {mirror_html}
    <h3>Checking a download yourself</h3>
    <ul>
      <li><strong>Hash.</strong> <code>sha256sum &lt;file&gt;.apk</code> (Windows: <code>certutil -hashfile &lt;file&gt;.apk SHA256</code>) must print the SHA-256 below. It is the same file as on the app's GitHub release.</li>
      <li><strong>Signing certificate.</strong> <code>apksigner verify --print-certs &lt;file&gt;.apk</code> must show the signer below as the certificate's SHA-256 digest. Each app always uses its own key; before publishing, the update run refuses any APK signed by another one.</li>
      <li><strong>Build provenance.</strong> Every release is attested by the GitHub Actions run that built it. With the GitHub CLI, the command under each APK checks that the file was built by that app's own workflow from its public code. The <em>attestations</em> link lists them on GitHub.</li>
    </ul>
    <p>This page is built from the signed index on every update run. If it ever disagrees with what your store app shows, trust your store app, and please <a href="https://github.com/VoidedKN0X/CtrlF-Droid/security">report it</a>.</p>
  </section>

  <section class="box">
    <h2>All APKs <span class="tag">{sum(len(a['versions']) for a in apps)}</span></h2>
    <table><tr><th>App and version</th><th>SHA-256, signer and attestation check</th><th>Links</th></tr>
    {''.join(rows)}
    </table>
  </section>
"""


# --- Feed -------------------------------------------------------------------

def atom_date(d):
    return d.strftime("%Y-%m-%dT%H:%M:%SZ")


entries = sorted(
    ((v["date"], a, v) for a in apps for v in a["versions"] if v["date"]),
    key=lambda t: (t[0], t[1]["pkg"], t[2]["code"]), reverse=True,
)
feed_entries = []
for d, app, v in entries:
    notes_file = ROOT / "metadata" / app["pkg"] / DEFAULT_LOCALE / "changelogs" / f"{v['code']}.txt"
    notes = notes_file.read_text(encoding="utf-8", errors="replace").strip() if notes_file.is_file() else ""
    text = f"{app['name']} {v['name']}: {app['summary']}" + (f"\n\n{notes}" if notes else "")
    feed_entries.append(f"""  <entry>
    <id>tag:voidedkn0x.github.io,2026:CtrlF-Droid:{e(app['pkg'])}:{v['code']}</id>
    <title>{e(app['name'])} {e(v['name'])}</title>
    <updated>{atom_date(d)}</updated>
    <link rel="alternate" type="text/html" href="{SITE_URL}apps/{e(app['pkg'])}.html"/>
    <content type="text">{e(text)}</content>
  </entry>""")
feed_updated = entries[0][0] if entries else (signed_at or datetime.now(timezone.utc))
feed = f"""<?xml version="1.0" encoding="utf-8"?>
<feed xmlns="http://www.w3.org/2005/Atom">
  <id>{SITE_URL}feed.xml</id>
  <title>CtrlF-Droid: new versions of the Ctrl apps</title>
  <updated>{atom_date(feed_updated)}</updated>
  <author><name>VKNXWorks</name></author>
  <link rel="self" type="application/atom+xml" href="{SITE_URL}feed.xml"/>
  <link rel="alternate" type="text/html" href="{SITE_URL}"/>
{chr(10).join(feed_entries)}
</feed>
"""


# --- Write ------------------------------------------------------------------

# Not published from repo/: `fdroid update` writes status/*.json (its command line, the runner's OS and
# paths, and the checkout's changed and untracked files) and its own unbranded landing page (index.html with
# index.png and index.css). Store apps only read entry.jar, index-v1.jar/json, index-v2.json, diff/, the
# icons, screenshots and APKs, so none of these is needed. Only the top level of repo/ is filtered.
REPO_NOT_PUBLISHED = {"status", "index.html", "index.png", "index.css"}


def _skip_repo_extras(directory, names):
    return [n for n in names if n in REPO_NOT_PUBLISHED] if Path(directory).resolve() == REPO.resolve() else []


shutil.copytree(REPO, SITE / "repo", ignore=_skip_repo_extras)
# Someone opening the repo address in a browser gets a short branded page instead of a 404.
repo_page = """
  <h1>CtrlF-Droid repo</h1>
  <p>This is the address your F-Droid store app reads the Ctrl apps from. To add the repo, open the
  <a href="../index.html">CtrlF-Droid page</a> and tap <strong>Add to F-Droid</strong>, or scan its QR code.</p>
"""
(SITE / "repo" / "index.html").write_text(page("CtrlF-Droid repo", repo_page, depth=1), encoding="utf-8")
shutil.copy(ROOT / "assets" / "icon.png", SITE / "ctrlf-droid.png")
(SITE / "style.css").write_text(STYLE.lstrip(), encoding="utf-8")
(SITE / "index.html").write_text(page("CtrlF-Droid", landing, description="The VKNXWorks Ctrl series in one F-Droid repo."), encoding="utf-8")
(SITE / "verify.html").write_text(page("Verify the APKs · CtrlF-Droid", verify), encoding="utf-8")
(SITE / "feed.xml").write_text(feed, encoding="utf-8")
(SITE / "fingerprint.txt").write_text(fingerprint + "\n")
(SITE / ".nojekyll").write_text("")
print(
    f"Site built with {len(apps)} apps and {sum(len(a['versions']) for a in apps)} APKs. "
    f"Fingerprint {fingerprint}"
)
