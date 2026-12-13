"""Unit tests for scripts/render_icons.py: finding the launcher layers across
drawable/mipmap folders, densities and formats, and refusing bad input.

    python -m unittest discover -s tests
"""
import base64
import struct
import subprocess
import sys
import tempfile
import unittest
import zlib
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent.parent / "scripts" / "render_icons.py"

TILE = """<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="108dp" android:height="108dp"
    android:viewportWidth="108" android:viewportHeight="108">
    <path android:pathData="M0,0h108v108h-108z" android:fillColor="{color}"/>
</vector>"""

ADAPTIVE = """<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android">
    <background android:drawable="{bg}"/>
    <foreground android:drawable="{fg}"/>
    <monochrome android:drawable="@mipmap/ic_launcher_object_mono"/>
</adaptive-icon>"""


def png(side):
    def chunk(kind, data):
        return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data))
    raw = b"".join(b"\x00" + b"\x00\x00\x00\x00" * side for _ in range(side))
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", side, side, 8, 6, 0, 0, 0))
            + chunk(b"IDAT", zlib.compress(raw)) + chunk(b"IEND", b""))


def webp(side):
    """A VP8L header with the given size (enough for the header check)."""
    bits = (side - 1) | ((side - 1) << 14) | (1 << 28)
    body = b"VP8L" + struct.pack("<I", 9) + b"\x2f" + struct.pack("<I", bits) + b"\x00" * 5
    return b"RIFF" + struct.pack("<I", 4 + len(body)) + b"WEBP" + body


class RenderIconsTest(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.root = Path(self.dir.name)
        self.app = self.root / "app-src"
        self.res = self.app / "app" / "src" / "main" / "res"
        self.res.mkdir(parents=True)
        (self.app / "app" / "build.gradle.kts").write_text('android { defaultConfig { applicationId = "com.example.app" } }')
        self.put("drawable/ic_launcher_tile.xml", TILE.format(color="#FFEEEEEE"))
        self.put("drawable-night/ic_launcher_tile.xml", TILE.format(color="#FF111111"))

    def tearDown(self):
        self.dir.cleanup()

    def put(self, rel, content):
        f = self.res / rel
        f.parent.mkdir(parents=True, exist_ok=True)
        if isinstance(content, bytes):
            f.write_bytes(content)
        else:
            f.write_text(content)
        return f

    def launcher(self, fg="@mipmap/ic_launcher_object", bg="@drawable/ic_launcher_tile", folder="mipmap-anydpi"):
        self.put(f"{folder}/ic_launcher.xml", ADAPTIVE.format(fg=fg, bg=bg))

    def run_script(self):
        out = self.root / "out.svg"
        bg_only = self.root / "bg.svg"
        p = subprocess.run([sys.executable, "-I", str(SCRIPT), str(self.app), str(out), str(bg_only)],
                           capture_output=True, text=True)
        return p, (out.read_text() if out.exists() else ""), (bg_only.read_text() if bg_only.exists() else "")

    def test_webp_foreground_uses_highest_density_light_bitmap(self):
        self.launcher()
        self.put("mipmap-mdpi/ic_launcher_object.webp", webp(108))
        self.put("mipmap-xxhdpi/ic_launcher_object.webp", webp(324))
        self.put("mipmap-xxxhdpi/ic_launcher_object.webp", webp(432))
        self.put("mipmap-night-xxxhdpi/ic_launcher_object.webp", webp(433))
        p, svg, bg = self.run_script()
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertEqual(p.stdout.strip(), "com.example.app")
        self.assertIn("data:image/webp;base64," + base64.b64encode(webp(432)).decode(), svg)
        self.assertIn("#eeeeee", svg)       # light tile, not drawable-night
        self.assertNotIn("#111111", svg)
        self.assertNotIn("<image", bg)      # background-only file has no foreground

    def test_png_foreground_and_anydpi_v26(self):
        self.launcher(folder="mipmap-anydpi-v26")
        self.put("mipmap-xhdpi/ic_launcher_object.png", png(216))
        p, svg, _ = self.run_script()
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertIn("data:image/png;base64,", svg)

    def test_vector_foreground_still_works(self):
        self.launcher(fg="@drawable/ic_launcher_fg")
        self.put("drawable/ic_launcher_fg.xml", TILE.format(color="#FF00FF00"))
        p, svg, _ = self.run_script()
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertIn("#00ff00", svg)

    def test_bitmap_xml_wrapper(self):
        self.launcher(fg="@drawable/fg_bitmap")
        self.put("drawable/fg_bitmap.xml",
                 '<bitmap xmlns:android="http://schemas.android.com/apk/res/android" android:src="@mipmap/ic_launcher_object"/>')
        self.put("mipmap-xxxhdpi/ic_launcher_object.webp", webp(432))
        p, svg, _ = self.run_script()
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertIn("data:image/webp;base64,", svg)

    def test_missing_resource_fails(self):
        self.launcher()
        p, _, _ = self.run_script()
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("Can't find @mipmap/ic_launcher_object", p.stderr)

    def test_fake_bitmap_is_refused(self):
        self.launcher()
        self.put("mipmap-xxxhdpi/ic_launcher_object.webp", b"<svg onload='x'/>")
        p, _, _ = self.run_script()
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("isn't a valid WEBP", p.stderr)

    def test_oversized_bitmap_is_refused(self):
        self.launcher()
        self.put("mipmap-xxxhdpi/ic_launcher_object.png", png(16)[:16] + struct.pack(">II", 9000, 9000) + b"\0" * 64)
        p, _, _ = self.run_script()
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("unexpected size", p.stderr)

    def test_symlinked_bitmap_is_ignored(self):
        self.launcher()
        secret = self.root / "secret.png"
        secret.write_bytes(png(432))
        (self.res / "mipmap-xxxhdpi").mkdir()
        (self.res / "mipmap-xxxhdpi" / "ic_launcher_object.png").symlink_to(secret)
        p, _, _ = self.run_script()
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("Can't find", p.stderr)

    def test_bad_reference_is_refused(self):
        self.launcher(fg="@mipmap/../../etc/passwd")
        p, _, _ = self.run_script()
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("Unsupported resource reference", p.stderr)


if __name__ == "__main__":
    unittest.main()
