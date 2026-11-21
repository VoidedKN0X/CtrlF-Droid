"""The store listing files of an app, and the checks they must pass.

Layout (the "fdroiddata" metadata layout documented by F-Droid in
"All About Descriptions, Graphics and Screenshots", read by `fdroid update`):

    metadata/<package>.yml                      Name, links, licence, AllowedAPKSigningKeys
    metadata/<package>/en-US/summary.txt        one line, at most 80 characters
    metadata/<package>/en-US/description.txt    at most 4000 characters
    metadata/<package>/nl/summary.txt           the same in Dutch (any other locale works too)
    metadata/<package>/nl/description.txt
    metadata/<package>/fr/..., metadata/<package>/de/...   French and German, the same way
    metadata/<package>/<locale>/phoneScreenshots/01.png ...   real screenshots, PNG or JPEG
    metadata/<package>/en-US/icon.png           store icon (rendered by render-icons.yml)
    metadata/<package>/en-US/changelogs/        "What's new", written by the update run

Summary and Description must not be in the .yml: `fdroid update` puts a .yml
Summary/Description in the index as the only text for every language, which
hides all translations. en-US is F-Droid's fallback language; F-Droid clients
show the listing in the phone's language when there is one.

Used by check_metadata.py (all checks) and build_site.py (reading the text).
Only the standard library is needed.
"""
import re
from pathlib import Path

DEFAULT_LOCALE = "en-US"
# The locales a listing should have besides en-US. A missing one is only a warning.
EXPECTED_LOCALES = ("nl", "fr", "de")
# en, en-US, nl, pt-BR, zh-Hans: the IETF tags F-Droid uses for folder names
LOCALE_RE = re.compile(r"^[a-z]{2,3}(-[A-Z]{2}|-[A-Z][a-z]{3})?$")
LIMITS = {"summary": 80, "description": 4000}  # F-Droid's limits (fdroidserver char_limits)
TEXT_FILES = {"summary.txt": "summary", "description.txt": "description"}
SCREENSHOT_DIRS = (
    "phoneScreenshots", "sevenInchScreenshots", "tenInchScreenshots",
    "tvScreenshots", "wearScreenshots",
)
GRAPHICS = ("icon", "featureGraphic", "promoGraphic", "tvBanner")
IMAGE_MAGIC = {"png": (b"\x89PNG\r\n\x1a\n",), "jpg": (b"\xff\xd8\xff",), "jpeg": (b"\xff\xd8\xff",)}
IMAGE_NAME_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]*\.(png|jpg|jpeg)$")
MAX_IMAGE_BYTES = 4 * 1024 * 1024  # a phone screenshot is well under this; keeps the site small
MAX_SCREENSHOTS = 12
CHANGELOG_RE = re.compile(r"^[0-9]+\.txt$")
# Characters that have no place in a listing: control characters (except tab and
# newline), bidi overrides/isolates and zero-width characters.
INVISIBLE_RE = re.compile("[\x00-\x08\x0b-\x1f\x7f-\x9f​-‏‪-‮⁠-⁩﻿]")


def read_text(root: Path, package: str, locale: str, field: str):
    """The summary or description of a package in one locale, or None if there is none."""
    path = Path(root) / "metadata" / package / locale / f"{field}.txt"
    if not path.is_file():
        return None
    text = path.read_text(encoding="utf-8")
    return text.strip("\n") if field == "summary" else text


def _check_text(path: Path, field: str, where: str, errors: list) -> None:
    try:
        text = path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        errors.append(f"{where}: not UTF-8 text")
        return
    if INVISIBLE_RE.search(text) or "\r" in text:
        errors.append(f"{where}: contains control or invisible characters (or Windows line endings)")
    if field == "summary":
        line = text.strip("\n")
        if not line.strip() or "\n" in line:
            errors.append(f"{where}: must be exactly one line of text")
        elif line != line.strip():
            errors.append(f"{where}: has spaces at the start or end")
        elif len(line) > LIMITS["summary"]:
            errors.append(
                f"{where}: {len(line)} characters, F-Droid cuts summaries off after {LIMITS['summary']}"
            )
    else:
        if not text.strip():
            errors.append(f"{where}: is empty")
        elif len(text) > LIMITS["description"]:
            errors.append(
                f"{where}: {len(text)} characters, F-Droid cuts descriptions off after {LIMITS['description']}"
            )


def _check_image(path: Path, where: str, errors: list) -> None:
    if path.is_symlink() or not path.is_file():
        errors.append(f"{where}: must be a plain file")
        return
    if not IMAGE_NAME_RE.match(path.name):
        errors.append(f"{where}: name it like 01.png or 01.jpg (letters, digits, '.', '_', '-')")
        return
    size = path.stat().st_size
    if size > MAX_IMAGE_BYTES:
        errors.append(f"{where}: {size // 1024} KB, the limit is {MAX_IMAGE_BYTES // 1024 // 1024} MB")
    ext = path.suffix[1:].lower()
    with path.open("rb") as f:
        head = f.read(8)
    if not any(head.startswith(m) for m in IMAGE_MAGIC.get(ext, ())):
        errors.append(f"{where}: is not a real {ext.upper()} file")


def check_app_folder(root: Path, package: str, errors: list, warnings: list) -> None:
    """Check metadata/<package>/: the listing text in every language, and the pictures."""
    folder = Path(root) / "metadata" / package
    rel = f"metadata/{package}"
    if not folder.is_dir():
        errors.append(f"{rel}/: missing; it needs {DEFAULT_LOCALE}/summary.txt and {DEFAULT_LOCALE}/description.txt")
        return
    locales = []
    for entry in sorted(folder.iterdir()):
        if entry.name.startswith("."):
            continue
        if not entry.is_dir() or entry.is_symlink():
            errors.append(f"{rel}/{entry.name}: only language folders (like en-US or nl) belong here")
        elif not LOCALE_RE.match(entry.name):
            errors.append(f"{rel}/{entry.name}: not a language code F-Droid understands (use en-US, nl, de, pt-BR ...)")
        else:
            locales.append(entry.name)

    for locale in locales:
        base = folder / locale
        found = set()
        for entry in sorted(base.iterdir()):
            where = f"{rel}/{locale}/{entry.name}"
            if entry.name.startswith("."):
                continue
            if entry.name in TEXT_FILES and entry.is_file() and not entry.is_symlink():
                found.add(TEXT_FILES[entry.name])
                _check_text(entry, TEXT_FILES[entry.name], where, errors)
            elif entry.name in SCREENSHOT_DIRS and entry.is_dir() and not entry.is_symlink():
                shots = sorted(p for p in entry.iterdir() if not p.name.startswith("."))
                if len(shots) > MAX_SCREENSHOTS:
                    errors.append(f"{where}: {len(shots)} pictures, keep it to {MAX_SCREENSHOTS} or fewer")
                for shot in shots:
                    _check_image(shot, f"{where}/{shot.name}", errors)
            elif entry.name == "changelogs" and entry.is_dir() and not entry.is_symlink():
                for log in entry.iterdir():
                    if not CHANGELOG_RE.match(log.name) or not log.is_file():
                        errors.append(f"{where}/{log.name}: changelogs/ only holds <versionCode>.txt files")
            elif entry.is_file() and entry.stem in GRAPHICS:
                _check_image(entry, where, errors)
            elif entry.name in ("name.txt", "title.txt"):
                errors.append(f"{where}: the app name comes from Name in metadata/{package}.yml; remove this file")
            else:
                errors.append(
                    f"{where}: unexpected; a language folder holds summary.txt, description.txt, "
                    f"{', '.join(SCREENSHOT_DIRS[:1])}/ and icon.png"
                )
        if locale == DEFAULT_LOCALE:
            for field in ("summary", "description"):
                if field not in found:
                    errors.append(f"{rel}/{locale}/{field}.txt: missing (English is the fallback for every phone)")
        elif found and len(found) < 2:
            missing = ({"summary", "description"} - found).pop()
            warnings.append(f"{rel}/{locale}/{missing}.txt: missing, so that part shows in English")

    if DEFAULT_LOCALE not in locales:
        errors.append(f"{rel}/{DEFAULT_LOCALE}/: missing; it needs summary.txt and description.txt")
    for locale in EXPECTED_LOCALES:
        if not (folder / locale / "summary.txt").is_file():
            warnings.append(f"{rel}/{locale}/: no listing in this language yet; it shows in English")
