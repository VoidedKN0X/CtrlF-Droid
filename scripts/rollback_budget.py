"""Keep the repo under GitHub Pages' size limit by dropping rollback copies first.

    python scripts/rollback_budget.py <repo dir> <budget in MiB>

The repo keeps each app's latest release plus up to two earlier ones, so people
can go back a version. GitHub Pages sites may be no larger than 1 GB, so when
all APKs together are over the budget, rollback copies are removed until they
fit: first the oldest copy of each app (largest first), then the previous
version (largest first). The latest version of an app is never removed here.
If even the latest versions alone are over the budget, this only warns; the
publish step will tell whether GitHub still accepts the site.

Only files named <package>_<versionCode>.apk (as add_apk.py saves them) are
looked at. Nothing here adds anything to the repo.
"""
import re
import sys
from collections import defaultdict
from pathlib import Path

APK_NAME_RE = re.compile(r"^(?P<package>[A-Za-z][A-Za-z0-9_.]*)_(?P<code>[0-9]+)\.apk$")
MIB = 1024 * 1024


def main() -> int:
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    repo, budget = Path(sys.argv[1]), int(sys.argv[2]) * MIB
    versions = defaultdict(list)  # package -> [(versionCode, path)]
    for apk in repo.glob("*.apk"):
        match = APK_NAME_RE.match(apk.name)
        if not match:
            print(f"::error::Unexpected APK file name {apk.name!r} in {repo}")
            return 1
        versions[match.group("package")].append((int(match.group("code")), apk))

    total = sum(p.stat().st_size for v in versions.values() for _, p in v)
    rollback = []  # (age, size, path): age 1 = previous version, 2 = the one before
    for package, items in versions.items():
        items.sort(reverse=True)
        for age, (_, path) in enumerate(items[1:], 1):
            rollback.append((age, path.stat().st_size, path))
    print(
        f"{sum(len(v) for v in versions.values())} APKs of {len(versions)} apps, "
        f"{total / MIB:.0f} MiB (budget {budget / MIB:.0f} MiB, {len(rollback)} rollback copies)"
    )

    # Oldest copies first, and the biggest of those first, so the fewest apps lose one.
    for age, size, path in sorted(rollback, key=lambda r: (-r[0], -r[1], r[2].name)):
        if total <= budget:
            break
        path.unlink()
        total -= size
        print(f"::warning::Over the size budget: dropped the rollback copy {path.name} ({size / MIB:.0f} MiB)")

    if total > budget:
        print(
            f"::warning::The latest versions alone are {total / MIB:.0f} MiB, over the "
            f"{budget / MIB:.0f} MiB budget. GitHub Pages sites may be no larger than 1 GB."
        )
    else:
        print(f"Repo APKs: {total / MIB:.0f} MiB, within the budget")
    return 0


if __name__ == "__main__":
    sys.exit(main())
