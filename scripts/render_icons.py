"""Turn each app's adaptive launcher icon into an SVG store icon.

Usage: python scripts/render_icons.py <app source checkout> <output.svg> [<background-only.svg>]

Android adaptive icons are a background and a foreground on a 108x108 canvas,
of which launchers show the middle 72x72. This draws both layers, crops to that
middle area and rounds the corners, so the result looks like the home-screen icon.

A layer can be a colour, a vector drawable or shape (XML), or a PNG / WebP bitmap,
referenced as @drawable/... or @mipmap/... . It is looked up the way Android picks
it for a light-theme phone: night, language and other non-density folders are
skipped, an XML drawable in a density-free folder wins, otherwise the bitmap with
the highest density is used. Bitmaps are only checked (real PNG / WebP header, size
limits) and embedded as they are; nothing from the app repo is ever run.
The optional third file gets the same icon without the foreground, so the workflow
can check that the foreground really rendered.
"""
import base64
import re
import struct
import sys
from xml.sax.saxutils import quoteattr
import xml.etree.ElementTree as ET
from pathlib import Path

A = "{http://schemas.android.com/apk/res/android}"
PACKAGE_RE = re.compile(r"^[A-Za-z][A-Za-z0-9_]*(\.[A-Za-z][A-Za-z0-9_]*)+$")
HEX_RE = re.compile(r"^[0-9A-Fa-f]{8}$")
AAPT = "{http://schemas.android.com/aapt}"

app_dir = Path(sys.argv[1])
out_file = Path(sys.argv[2])
res = app_dir / "app" / "src" / "main" / "res"
# Only read files inside the checkout: no symlinked res folder or files.
if not res.is_dir() or res.resolve() != app_dir.resolve() / "app" / "src" / "main" / "res":
    raise SystemExit(f"No res folder in {app_dir} (or it is a symlink)")

MAX_XML_BYTES = 1024 * 1024      # a launcher drawable or values file is a few KB
MAX_BITMAP_BYTES = 4 * 1024 * 1024
MAX_BITMAP_SIDE = 4096

# ---- resources -------------------------------------------------------------

colors = {}
for values in sorted(res.glob("values*/")):
    if values.is_symlink() or ("night" in values.name and colors):
        continue
    for xml in values.glob("*.xml"):
        if xml.is_symlink() or not xml.is_file() or xml.stat().st_size > MAX_XML_BYTES:
            continue
        try:
            root = ET.parse(xml).getroot()
        except ET.ParseError:
            continue
        for c in root.iter("color"):
            colors.setdefault(c.get("name"), (c.text or "").strip())

ANDROID_COLORS = {"white": "#FFFFFFFF", "black": "#FF000000", "transparent": "#00000000"}


def resolve_color(value, depth=0):
    """Return (#rrggbb, alpha 0-1) for an Android colour value or reference."""
    if value is None or depth > 5:
        return None
    value = value.strip()
    if value.startswith("@android:color/"):
        value = ANDROID_COLORS.get(value.split("/", 1)[1], "#FF000000")
    elif value.startswith("@color/"):
        return resolve_color(colors.get(value.split("/", 1)[1]), depth + 1)
    if not value.startswith("#"):
        return None
    h = value[1:]
    if len(h) == 3:
        h = "F" + h
    if len(h) == 4:
        h = "".join(ch * 2 for ch in h)
    if len(h) == 6:
        h = "FF" + h
    if not HEX_RE.match(h):  # only plain hex colours reach the SVG
        return None
    alpha = int(h[0:2], 16) / 255
    return "#" + h[2:].lower(), alpha


# ---- resource lookup ------------------------------------------------------

REF_RE = re.compile(r"^@(drawable|mipmap)/([a-z0-9_]{1,100})$")
DENSITIES = {"ldpi": 120, "mdpi": 160, "tvdpi": 213, "hdpi": 240, "xhdpi": 320,
             "xxhdpi": 480, "xxxhdpi": 640, "nodpi": 1, "anydpi": 0}
VERSION_RE = re.compile(r"^v\d{1,3}$")


def folder_rank(folder, kind):
    """None if Android wouldn't use this folder on a light-theme, English phone;
    otherwise (density or None, API level) from its qualifiers."""
    parts = folder.name.split("-")
    if parts[0] != kind:
        return None
    density, api = None, 0
    for q in parts[1:]:
        if q in DENSITIES:
            density = q
        elif VERSION_RE.match(q):
            api = int(q[1:])
        else:  # night, a language, land, ldrtl, ... : not the default icon
            return None
    return density, api


def find_resource(ref):
    """The file for @drawable/name or @mipmap/name: (path, "xml" | "png" | "webp")."""
    m = REF_RE.match(ref or "")
    if not m:
        raise SystemExit(f"Unsupported resource reference {ref!r}")
    kind, name = m.groups()
    xmls, bitmaps = [], []
    for folder in res.iterdir():
        if not folder.is_dir() or folder.is_symlink():
            continue
        rank = folder_rank(folder, kind)
        if rank is None:
            continue
        density, api = rank
        for ext in ("xml", "png", "webp"):
            f = folder / f"{name}.{ext}"
            if not f.is_file() or f.is_symlink():
                continue
            if ext == "xml":
                # anydpi / no density first, then the newest API level
                xmls.append(((density in (None, "anydpi")), api, -DENSITIES.get(density or "mdpi", 160), str(f), f))
            else:
                dpi = DENSITIES[density] if density else DENSITIES["mdpi"]
                bitmaps.append((dpi, api, ext == "png", str(f), f, ext))
    if xmls and (max(xmls)[0] or not bitmaps):
        return max(xmls)[-1], "xml"
    if bitmaps:
        best = max(bitmaps)
        return best[4], best[5]
    if xmls:
        return max(xmls)[-1], "xml"
    raise SystemExit(f"Can't find {ref}")


def parse_xml(f):
    if f.stat().st_size > MAX_XML_BYTES:
        raise SystemExit(f"{f} is too big for a launcher drawable")
    return ET.parse(f).getroot()


def bitmap_size(data, ext):
    """(width, height) from a PNG or WebP header; refuses anything else."""
    if ext == "png":
        if data[:8] != b"\x89PNG\r\n\x1a\n" or data[12:16] != b"IHDR":
            return None
        return struct.unpack(">II", data[16:24])
    if data[:4] != b"RIFF" or data[8:12] != b"WEBP" or len(data) < 30:
        return None
    if struct.unpack("<I", data[4:8])[0] + 8 != len(data):
        return None
    chunk = data[12:16]
    if chunk == b"VP8X":
        w = int.from_bytes(data[24:27], "little") + 1
        h = int.from_bytes(data[27:30], "little") + 1
        return w, h
    if chunk == b"VP8L" and data[20] == 0x2F:
        bits = int.from_bytes(data[21:25], "little")
        return (bits & 0x3FFF) + 1, ((bits >> 14) & 0x3FFF) + 1
    if chunk == b"VP8 " and data[23:26] == b"\x9d\x01\x2a":
        w, h = struct.unpack("<HH", data[26:30])
        return w & 0x3FFF, h & 0x3FFF
    return None


def bitmap_layer(f, ext):
    """The bitmap stretched over the 108x108 layer, as Android draws a layer bitmap."""
    if f.stat().st_size > MAX_BITMAP_BYTES:
        raise SystemExit(f"{f} is too big for a launcher bitmap")
    data = f.read_bytes()
    size = bitmap_size(data, ext)
    if not size:
        raise SystemExit(f"{f} isn't a valid {ext.upper()} file")
    w, h = size
    if not (16 <= w <= MAX_BITMAP_SIDE and 16 <= h <= MAX_BITMAP_SIDE):
        raise SystemExit(f"{f} has an unexpected size {w}x{h}")
    uri = f"data:image/{ext};base64," + base64.b64encode(data).decode("ascii")
    return f'<image x="0" y="0" width="108" height="108" preserveAspectRatio="none" href="{uri}"/>'


# ---- vector drawable -> svg ------------------------------------------------

defs = []
counter = [0]


def num(el, attr, default=0.0):
    v = el.get(A + attr)
    return float(v) if v is not None else default


def gradient(el):
    counter[0] += 1
    gid = f"g{counter[0]}"
    kind = el.get(A + "type", "linear")
    stops = []
    for item in el.findall("item"):
        c = resolve_color(item.get(A + "color")) or ("#000000", 1)
        stops.append((float(item.get(A + "offset", 0)), c))
    if not stops:
        names = [("startColor", 0), ("centerColor", 0.5), ("endColor", 1)]
        for attr, off in names:
            c = resolve_color(el.get(A + attr))
            if c:
                stops.append((off, c))
    stop_xml = "".join(
        f'<stop offset="{o}" stop-color="{c}" stop-opacity="{a:.3f}"/>' for o, (c, a) in stops
    )
    if kind == "radial":
        defs.append(
            f'<radialGradient id="{gid}" gradientUnits="userSpaceOnUse" '
            f'cx="{num(el, "centerX")}" cy="{num(el, "centerY")}" r="{num(el, "gradientRadius", 1)}">'
            f"{stop_xml}</radialGradient>"
        )
    elif kind == "sweep":  # no SVG equivalent; use the first colour
        return stops[0][1][0] if stops else "#000000", stops[0][1][1] if stops else 1
    else:
        defs.append(
            f'<linearGradient id="{gid}" gradientUnits="userSpaceOnUse" '
            f'x1="{num(el, "startX")}" y1="{num(el, "startY")}" x2="{num(el, "endX")}" y2="{num(el, "endY")}">'
            f"{stop_xml}</linearGradient>"
        )
    return f"url(#{gid})", 1.0


def paint(el, attr):
    """Paint for fillColor / strokeColor: plain colour or an aapt:attr gradient."""
    for inline in el.findall(AAPT + "attr"):
        if inline.get("name") == "android:" + attr:
            g = inline.find("gradient")
            if g is not None:
                return gradient(g)
    c = resolve_color(el.get(A + attr))
    return c if c else None


def convert(el):
    tag = el.tag
    if tag == "group":
        px, py = num(el, "pivotX"), num(el, "pivotY")
        tx, ty = num(el, "translateX"), num(el, "translateY")
        sx, sy = num(el, "scaleX", 1), num(el, "scaleY", 1)
        rot = num(el, "rotation")
        t = f"translate({tx + px} {ty + py}) rotate({rot}) scale({sx} {sy}) translate({-px} {-py})"
        inner = []
        clip = None
        for child in el:
            if child.tag == "clip-path":
                counter[0] += 1
                clip = f"c{counter[0]}"
                defs.append(f'<clipPath id="{clip}"><path d={quoteattr(child.get(A + "pathData") or "")}/></clipPath>')
                continue
            s = convert(child)
            if s:
                inner.append(f'<g clip-path="url(#{clip})">{s}</g>' if clip else s)
        return f'<g transform="{t}">{"".join(inner)}</g>'
    if tag == "path":
        d = el.get(A + "pathData")
        if not d:
            return ""
        attrs = [f"d={quoteattr(d)}"]
        fill = paint(el, "fillColor")
        if fill:
            attrs.append(f'fill="{fill[0]}" fill-opacity="{fill[1] * num(el, "fillAlpha", 1):.3f}"')
        else:
            attrs.append('fill="none"')
        if el.get(A + "fillType") == "evenOdd":
            attrs.append('fill-rule="evenodd"')
        stroke = paint(el, "strokeColor")
        width = num(el, "strokeWidth", 0)
        if stroke and width > 0:
            attrs.append(
                f'stroke="{stroke[0]}" stroke-opacity="{stroke[1] * num(el, "strokeAlpha", 1):.3f}" '
                f'stroke-width="{width}"'
            )
            cap = el.get(A + "strokeLineCap")
            join = el.get(A + "strokeLineJoin")
            if cap:
                attrs.append(f"stroke-linecap={quoteattr(cap)}")
            if join:
                attrs.append(f"stroke-linejoin={quoteattr(join)}")
            if el.get(A + "strokeMiterLimit"):
                attrs.append(f"stroke-miterlimit={quoteattr(el.get(A + 'strokeMiterLimit'))}")
        return f'<path {" ".join(attrs)}/>'
    return ""


def layer(drawable_ref, depth=0):
    """SVG for one adaptive-icon layer, scaled onto the 108x108 canvas."""
    if not drawable_ref:
        return ""
    drawable_ref = drawable_ref.strip()
    if drawable_ref.startswith(("@color/", "@android:color/", "#")):
        c = resolve_color(drawable_ref) or ("#000000", 1)
        return f'<rect width="108" height="108" fill="{c[0]}" fill-opacity="{c[1]:.3f}"/>'
    if depth > 3:
        raise SystemExit(f"Too many nested references at {drawable_ref}")
    f, ext = find_resource(drawable_ref)
    if ext != "xml":
        return bitmap_layer(f, ext)
    root = parse_xml(f)
    if root.tag == "bitmap":  # <bitmap android:src="@drawable/..."/> around a PNG / WebP
        src = (root.get(A + "src") or "").strip()
        target, target_ext = find_resource(src)
        if target_ext == "xml":
            raise SystemExit(f"<bitmap> in {f} points at another XML file")
        return bitmap_layer(target, target_ext)
    if root.tag == "shape":  # simple solid-colour shape drawable
        solid = root.find("solid")
        c = resolve_color(solid.get(A + "color")) if solid is not None else ("#000000", 1)
        return f'<rect width="108" height="108" fill="{c[0]}" fill-opacity="{c[1]:.3f}"/>'
    if root.tag != "vector":
        raise SystemExit(f"Unsupported drawable type <{root.tag}> in {f}")
    vw, vh = num(root, "viewportWidth", 108), num(root, "viewportHeight", 108)
    body = "".join(convert(child) for child in root)
    return f'<g transform="scale({108 / vw} {108 / vh})">{body}</g>'


launcher, launcher_ext = find_resource("@mipmap/ic_launcher")
if launcher_ext != "xml":
    raise SystemExit("No adaptive ic_launcher.xml found")

icon = parse_xml(launcher)
if icon.tag != "adaptive-icon":
    raise SystemExit(f"{launcher} isn't an <adaptive-icon>")
bg = icon.find("background")
fg = icon.find("foreground")
if fg is None or not fg.get(A + "drawable"):
    raise SystemExit(f"{launcher} has no foreground drawable")
bg_svg = layer(bg.get(A + "drawable") if bg is not None else None)
fg_svg = layer(fg.get(A + "drawable"))


def write_svg(path, layers):
    svg = (
        '<svg xmlns="http://www.w3.org/2000/svg" width="512" height="512" viewBox="18 18 72 72">'
        f'<defs><clipPath id="mask"><rect x="18" y="18" width="72" height="72" rx="16"/></clipPath>{"".join(defs)}</defs>'
        f'<g clip-path="url(#mask)">{layers}</g></svg>'
    )
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(svg)


write_svg(out_file, bg_svg + fg_svg)
if len(sys.argv) > 3:
    write_svg(Path(sys.argv[3]), bg_svg)

gradle = (app_dir / "app" / "build.gradle.kts").read_text()
m = re.search(r'applicationId\s*=\s*"([^"]+)"', gradle)
package = m.group(1) if m else ""
if not PACKAGE_RE.match(package):  # used as a folder name by the workflow
    raise SystemExit(f"No valid applicationId in {app_dir}/app/build.gradle.kts")
print(package)
