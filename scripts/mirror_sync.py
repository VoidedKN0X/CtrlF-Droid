"""Copy the published CtrlF-Droid repo to a mirror, or check that it is served in full.

    python mirror_sync.py <repo URL with ?fingerprint=...> <mirror folder>
    python mirror_sync.py --check <repo URL with ?fingerprint=...> [--timestamp MS] [--packages LIST]

Needs the official F-Droid tools (fdroidserver, which brings Python's requests
and the index verification) and Java's jarsigner, which fdroidserver uses to
check the index signatures. Nothing here holds or needs a signing key: a
mirror serves the exact files the update run signed and published.

Mirror mode (run it on the mirror server, e.g. from cron every hour):
  1. downloads entry.jar and checks its signature and that it was signed by
     the key in the URL's fingerprint (fdroidserver's own check),
  2. downloads index-v2.json and checks its SHA-256 against the signed entry,
     and index-v1.jar / index-v1.json the same way (signature, then content),
  3. downloads every file the signed index lists (APKs, icons, screenshots,
     index diffs) into a fresh folder, checking each SHA-256, reusing files
     that are already in the mirror and unchanged,
  4. only when everything checked out, swaps the fresh folder in as
     <mirror folder>/repo. On any error the mirror keeps its last good copy.
  Serve <mirror folder> at an address ending in /fdroid, so the repo is at
  https://<your host>/fdroid/repo, the layout F-Droid expects for mirrors.

Check mode (the update workflow runs it after publishing): the same signature
and hash checks on the live index, then a HEAD request for every listed file
to see that it is there with the right size. --timestamp waits (up to about
ten minutes) until the live index is the one just published; --packages is a
comma-separated list of package names that must all be in it.
"""
import argparse
import hashlib
import json
import os
import re
import shutil
import sys
import tempfile
import time
import urllib.parse
import zipfile
from pathlib import Path

import requests
from fdroidserver import common, index as fdroid_index

TIMEOUT = 120
TRIES = 4
INDEX_FILES = ("entry.jar", "entry.json", "index-v2.json", "index-v1.jar", "index-v1.json")


class MirrorError(Exception):
    pass


def split_url(url):
    parts = urllib.parse.urlsplit(url)
    fingerprint = urllib.parse.parse_qs(parts.query).get("fingerprint", [""])[0]
    fingerprint = "".join(c for c in fingerprint.upper() if c in "0123456789ABCDEF")
    if parts.scheme != "https" or len(fingerprint) != 64:
        raise MirrorError("Give the https:// repo address with ?fingerprint=<64 hex digits>")
    base = urllib.parse.urlunsplit((parts.scheme, parts.netloc, parts.path.rstrip("/"), "", ""))
    return base, fingerprint


def get(session, url, stream=False):
    problem = ""
    for attempt in range(1, TRIES + 1):
        try:
            r = session.get(url, timeout=TIMEOUT, stream=stream)
            if r.status_code == 200:
                return r
            problem = f"HTTP {r.status_code}"
            if r.status_code == 404:
                break  # not there; trying again won't help
        except requests.RequestException as e:
            problem = str(e)
        if attempt < TRIES:
            time.sleep(attempt * 10)
    raise MirrorError(f"Couldn't download {url} ({problem})")


def save(session, url, dest, sha256=None, size=None):
    """Download url to dest, checking the SHA-256 and size when given."""
    dest.parent.mkdir(parents=True, exist_ok=True)
    digest = hashlib.sha256()
    tmp = dest.with_name(dest.name + ".part")
    with get(session, url, stream=True) as r, open(tmp, "wb") as f:
        for chunk in r.iter_content(1 << 20):
            digest.update(chunk)
            f.write(chunk)
    if sha256 and digest.hexdigest() != sha256:
        tmp.unlink()
        raise MirrorError(f"{url} doesn't match the SHA-256 in the signed index")
    if size is not None and tmp.stat().st_size != size:
        tmp.unlink()
        raise MirrorError(f"{url} has the wrong size")
    tmp.rename(dest)


def jar_member(jar_path, name):
    with zipfile.ZipFile(jar_path) as jar:
        return jar.read(name)


def verified_indexes(session, base, fingerprint, workdir):
    """Download and verify the index files. Returns (entry, index-v2 dict, {name: path})."""
    files = {}
    for name in ("entry.jar", "index-v1.jar"):
        files[name] = workdir / name
        save(session, f"{base}/{name}", files[name])
    # fdroidserver's own checks: a valid JAR signature by the key with this fingerprint.
    entry, _key, _fp = fdroid_index.get_index_from_jar(str(files["entry.jar"]), fingerprint)
    fdroid_index.get_index_from_jar(str(files["index-v1.jar"]), fingerprint, allow_deprecated=True)

    index_name = entry["index"]["name"].lstrip("/")
    if index_name != "index-v2.json":
        raise MirrorError(f"Unexpected index name {index_name!r} in entry.jar")
    files["index-v2.json"] = workdir / "index-v2.json"
    save(session, f"{base}/index-v2.json", files["index-v2.json"], entry["index"]["sha256"], entry["index"].get("size"))
    # The plain .json copies must be exactly what is inside the signed .jar files.
    for plain, jar in (("entry.json", "entry.jar"), ("index-v1.json", "index-v1.jar")):
        files[plain] = workdir / plain
        save(session, f"{base}/{plain}", files[plain])
        if files[plain].read_bytes() != jar_member(files[jar], plain):
            raise MirrorError(f"{plain} differs from the copy inside the signed {jar}")
    index_v2 = json.loads(files["index-v2.json"].read_text(encoding="utf-8"))
    return entry, index_v2, files


def listed_files(entry, index_v2):
    """Every file the signed indexes point at: {path: (sha256, size)}."""
    found = {}

    def walk(node):
        if isinstance(node, dict):
            name, sha = node.get("name"), node.get("sha256")
            if isinstance(name, str) and isinstance(sha, str) and name.startswith("/"):
                found[name.lstrip("/")] = (sha.lower(), node.get("size"))
            for value in node.values():
                walk(value)
        elif isinstance(node, list):
            for value in node:
                walk(value)

    walk(index_v2)
    walk(entry.get("diffs", {}))
    for path in found:
        parts = Path(path).parts
        if not parts or any(p in ("", ".", "..") for p in parts) or path.startswith("/"):
            raise MirrorError(f"Refusing the unsafe path {path!r} from the index")
    return found


def mirror(url, dest):
    base, fingerprint = split_url(url)
    dest = Path(dest).resolve()
    dest.mkdir(parents=True, exist_ok=True)
    live = dest / "repo"
    session = requests.Session()
    session.headers["User-Agent"] = "CtrlF-Droid mirror sync"
    fresh = Path(tempfile.mkdtemp(prefix=".repo-new-", dir=dest))
    try:
        entry, index_v2, index_files = verified_indexes(session, base, fingerprint, fresh)
        files = listed_files(entry, index_v2)
        reused = 0
        for path, (sha, size) in sorted(files.items()):
            target = fresh / path
            old = live / path
            if old.is_file() and not old.is_symlink() and sha256_file(old) == sha:
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(old, target)
                reused += 1
                continue
            save(session, f"{base}/{path}", target, sha, size if isinstance(size, int) else None)
        extras = copy_extras(session, base, fresh, index_files)
        print(f"Checked {len(files)} files ({reused} unchanged) and {len(index_files)} index files; "
              f"{extras} files for older store apps")
        old_copy = dest / ".repo-old"
        if old_copy.exists():
            shutil.rmtree(old_copy)
        if live.exists():
            os.rename(live, old_copy)
        os.rename(fresh, live)
        if old_copy.exists():
            shutil.rmtree(old_copy)
        print(f"Mirror updated: {live} (index timestamp {entry.get('timestamp')})")
    except BaseException:
        shutil.rmtree(fresh, ignore_errors=True)
        raise


ICON_DIRS = ("icons", "icons-120", "icons-160", "icons-240", "icons-320", "icons-480", "icons-640")
SAFE_NAME = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]*$")


def copy_extras(session, base, fresh, index_files):
    """Files only older store apps use, which the v2 index doesn't list with a hash:
    the old index.jar/index.xml (index.jar is signed and checked by those apps) and the
    app icons in icons-*/ that index-v1 names. Best effort: a missing one is skipped."""
    names = ["index.jar", "index.xml"]
    index_v1 = json.loads(index_files["index-v1.json"].read_text(encoding="utf-8"))
    for app in index_v1.get("apps", []):
        icon = app.get("icon")
        if isinstance(icon, str) and SAFE_NAME.match(icon):
            names += [f"{d}/{icon}" for d in ICON_DIRS]
    copied = 0
    for name in names:
        target = fresh / name
        if target.exists():
            continue
        try:
            save(session, f"{base}/{name}", target)
            copied += 1
        except MirrorError:
            pass
    return copied


def sha256_file(path):
    digest = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def check(url, timestamp=None, packages=""):
    base, fingerprint = split_url(url)
    session = requests.Session()
    session.headers["User-Agent"] = "CtrlF-Droid live check"
    with tempfile.TemporaryDirectory() as tmp:
        problem = ""
        for attempt in range(1, 13):
            try:
                entry, index_v2, _files = verified_indexes(session, base, fingerprint, Path(tmp))
            except MirrorError as e:
                # Right after publishing, a cache can briefly mix old and new index files.
                if timestamp is None:
                    raise
                problem = str(e)
            else:
                if timestamp is None or int(entry.get("timestamp", 0)) >= timestamp:
                    break
                problem = f"the live index is still an older one ({entry.get('timestamp')})"
            print(f"Not there yet: {problem}; waiting ({attempt}/12)")
            time.sleep(50)
        else:
            raise MirrorError(f"The live index at {base} never became the one just published ({timestamp}): {problem}")
    live_packages = set(index_v2.get("packages", {}))
    wanted = {p for p in packages.split(",") if p}
    missing = sorted(wanted - live_packages)
    if missing:
        raise MirrorError(f"Published but not served: {', '.join(missing)}")
    files = listed_files(entry, index_v2)
    bad = []
    for path, (_sha, size) in sorted(files.items()):
        try:
            r = session.head(f"{base}/{path}", timeout=TIMEOUT, allow_redirects=True,
                             headers={"Accept-Encoding": "identity"})
            length = r.headers.get("Content-Length")
            if r.status_code != 200 or (isinstance(size, int) and length is not None and int(length) != size):
                bad.append(f"{path} (HTTP {r.status_code}, {length} bytes, expected {size})")
        except requests.RequestException as e:
            bad.append(f"{path} ({e})")
    if bad:
        raise MirrorError("Listed in the signed index but not served correctly: " + "; ".join(bad[:20]))
    apks = sum(len(p.get("versions", {})) for p in index_v2.get("packages", {}).values())
    print(
        f"Live repo OK: signed by {fingerprint[:16]}…, {len(live_packages)} apps, {apks} APKs, "
        f"all {len(files)} listed files served with the right size"
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--check", action="store_true", help="only check the live repo")
    parser.add_argument("--timestamp", type=int, help="with --check: wait for this index timestamp (ms)")
    parser.add_argument("--packages", default="", help="with --check: packages that must be served")
    parser.add_argument("url")
    parser.add_argument("dest", nargs="?")
    args = parser.parse_args()
    # fdroidserver finds jarsigner through its config; read it away from any repo's config.yml.
    cwd = os.getcwd()
    with tempfile.TemporaryDirectory() as empty:
        os.chdir(empty)
        common.config = common.read_config()
        os.chdir(cwd)
    try:
        if args.check:
            check(args.url, args.timestamp, args.packages)
        elif args.dest:
            mirror(args.url, args.dest)
        else:
            parser.error("give a mirror folder, or --check")
    except (MirrorError, fdroid_index.VerificationException, KeyError, ValueError) as e:
        print(f"::error::{' '.join(str(e).split())}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
