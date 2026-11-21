"""Check a downloaded release APK and add it to the F-Droid repo.

    python scripts/add_apk.py <owner/repo> <apk> <release-notes.md> <repo dir>
                              [--release <release.json>] [--record <releases.jsonl>] [--older]

--release  the GitHub API JSON of the release the APK came from. If GitHub lists
           a SHA-256 digest for the asset, the downloaded file must match it.
--record   append one JSON line about the added APK (package, versionCode, tag,
           release date, SHA-256, signer) for the website's verification page.
--older    the APK is a rollback copy from an earlier release: the latest
           release of the same app must already be in <repo dir>, and this
           APK's versionCode must be lower than the latest one's.

The APK is only added if all of these hold, otherwise this exits non-zero and
the workflow stops before anything is signed or published:
  * its signatures verify with `apksigner verify` (Google's verifier: checks
    every v1/v2/v3/v3.1 signature and v3 key-rotation lineage), with a valid v2
    or v3 signature, and every signer apksigner verified has its SHA-256 listed
    in that listing's AllowedAPKSigningKeys,
  * every certificate in the v2/v3/v3.1 signing blocks, read independently by
    apk_signers.py (which also rejects malformed or duplicate blocks), is
    listed there too,
  * its package name has a listing in metadata/<package>.yml,
  * that listing's SourceCode is the GitHub repo the APK was downloaded from
    (so one app's release can't ship an APK for another app).
`fdroid update` then verifies the signatures with the same apksigner and checks
AllowedAPKSigningKeys again before signing the index.
The APK is saved as <package>_<versionCode>.apk, never under the asset's name.
"""
import argparse
import hashlib
import json
import re
import shutil
import sys
from pathlib import Path

import yaml

try:  # androguard 4.x
    from androguard.core.apk import APK
except ImportError:  # androguard 3.x
    from androguard.core.bytecodes.apk import APK

from apk_signers import ApkError, signer_sha256s, verified_signer_sha256s
from whats_new import PACKAGE_RE, write as write_whats_new

ROOT = Path(__file__).resolve().parent.parent
REPO_RE = re.compile(r"^[A-Za-z0-9-]+/[A-Za-z0-9._-]+$")
SHA256_RE = re.compile(r"^[0-9a-f]{64}$")


def fail(msg: str) -> None:
    print(f"::error::{msg}")
    sys.exit(1)


TAG_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._+-]*$")
DATE_RE = re.compile(r"^[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z$")
APK_NAME_RE = re.compile(r"^(?P<package>.+)_(?P<code>[0-9]+)\.apk$")


def sha256_of(path: str) -> str:
    digest = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def load_release(path: str, gh_repo: str) -> dict:
    try:
        release = json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        fail(f"{gh_repo}: can't read the release details {path} ({e})")
    if not isinstance(release, dict):
        fail(f"{gh_repo}: the release details are not a JSON object")
    return release


def check_asset_digest(release: dict, apk_name: str, file_sha256: str, gh_repo: str) -> None:
    """If GitHub lists a SHA-256 for this asset, the downloaded file must have it."""
    assets = [a for a in release.get("assets") or [] if isinstance(a, dict) and a.get("name") == apk_name]
    if len(assets) != 1:
        fail(f"{gh_repo}: {apk_name} is not listed exactly once in its release")
    digest = assets[0].get("digest")
    if not digest:
        print(f"{gh_repo}: GitHub lists no digest for {apk_name}; checked by signature only")
        return
    if not isinstance(digest, str) or not digest.startswith("sha256:"):
        fail(f"{gh_repo}: unexpected digest {digest!r} for {apk_name}")
    if digest[len("sha256:"):].lower() != file_sha256:
        fail(
            f"{gh_repo}: {apk_name} doesn't match the SHA-256 GitHub lists for it "
            f"({digest}, downloaded file sha256:{file_sha256}) - not publishing"
        )


def main() -> None:
    parser = argparse.ArgumentParser(description="Check a release APK and add it to the repo.")
    parser.add_argument("gh_repo")
    parser.add_argument("apk_path")
    parser.add_argument("notes_path")
    parser.add_argument("repo_dir")
    parser.add_argument("--release")
    parser.add_argument("--record")
    parser.add_argument("--older", action="store_true")
    args = parser.parse_args()
    gh_repo, apk_path, notes_path, repo_dir = args.gh_repo, args.apk_path, args.notes_path, args.repo_dir
    if not REPO_RE.match(gh_repo):
        fail(f"Bad repo name {gh_repo!r} in apps.txt")
    apk_name = Path(apk_path).name
    file_sha256 = sha256_of(apk_path)
    release = load_release(args.release, gh_repo) if args.release else {}
    if args.release:
        check_asset_digest(release, apk_name, file_sha256, gh_repo)

    try:
        signers = signer_sha256s(apk_path)
    except (ApkError, OSError) as e:
        fail(f"{gh_repo}: {Path(apk_path).name} has no usable v2/v3 signature ({e})")
    try:
        verified = verified_signer_sha256s(apk_path)
    except ApkError as e:
        fail(f"{gh_repo}: {Path(apk_path).name} failed signature verification ({e})")

    apk = APK(apk_path)
    package = apk.get_package() or ""
    version_code = str(apk.get_androidversion_code() or "")
    if not PACKAGE_RE.match(package):
        fail(f"{gh_repo}: APK has an invalid package name {package!r}")
    if not version_code.isdigit() or int(version_code) < 1:
        fail(f"{gh_repo}: APK has an invalid versionCode {version_code!r}")

    meta_file = ROOT / "metadata" / f"{package}.yml"
    if not meta_file.is_file():
        fail(f"{gh_repo}: no listing metadata/{package}.yml for package {package}")
    meta = yaml.safe_load(meta_file.read_text(encoding="utf-8")) or {}

    source = str(meta.get("SourceCode", "")).rstrip("/").lower()
    if source != f"https://github.com/{gh_repo}".lower():
        fail(f"{gh_repo}: package {package} belongs to {meta.get('SourceCode')}, not this repo")

    allowed = {str(k).lower() for k in meta.get("AllowedAPKSigningKeys") or []}
    if not allowed or not all(SHA256_RE.match(k) for k in allowed):
        fail(f"{package}: AllowedAPKSigningKeys is missing or malformed in {meta_file.name}")
    unknown = sorted({s for s in signers + verified if s not in allowed})
    if unknown:
        fail(
            f"{gh_repo}: {Path(apk_path).name} is signed by an unexpected certificate "
            f"{', '.join(unknown)} - not publishing. If the app's signing key really "
            f"changed, update AllowedAPKSigningKeys in {meta_file.name}."
        )

    if args.older:
        # A rollback copy: the latest release of this app is already in, and is newer.
        published = [
            int(m.group("code"))
            for m in (APK_NAME_RE.match(p.name) for p in Path(repo_dir).glob(f"{package}_*.apk"))
            if m and m.group("package") == package
        ]
        if not published:
            fail(f"{gh_repo}: {package} {version_code} from an earlier release, but the latest release of {package} isn't in the repo")
        if int(version_code) >= max(published):
            fail(
                f"{gh_repo}: the earlier release {release.get('tag_name')!r} has {package} versionCode "
                f"{version_code}, not lower than the latest release's {max(published)} - not publishing"
            )

    dest = Path(repo_dir) / f"{package}_{version_code}.apk"
    if dest.exists():
        fail(f"{gh_repo}: more than one APK with {package} versionCode {version_code}")
    shutil.move(apk_path, dest)
    role = "earlier release, kept for rollback" if args.older else "latest release"
    print(f"{gh_repo}: {package} {version_code} ({role}) signed by {', '.join(signers)} -> {dest}")

    if args.record:
        tag = release.get("tag_name")
        published_at = release.get("published_at")
        record = {
            "package": package,
            "versionCode": int(version_code),
            "repo": gh_repo,
            "tag": tag if isinstance(tag, str) and TAG_RE.match(tag) else None,
            "published": published_at if isinstance(published_at, str) and DATE_RE.match(published_at) else None,
            "asset": apk_name,
            "sha256": file_sha256,
            "signers": sorted(set(signers)),
            "rollback": bool(args.older),
        }
        with open(args.record, "a", encoding="utf-8") as f:
            f.write(json.dumps(record, sort_keys=True) + "\n")

    try:
        write_whats_new(package, int(version_code), notes_path)
    except Exception as e:  # "What's new" is optional; never block the update on it
        print(f"::warning::Couldn't add What's new for {gh_repo}: {e}")


if __name__ == "__main__":
    main()
