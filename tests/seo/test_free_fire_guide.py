import re
from pathlib import Path
import unittest


HTML = Path(__file__).resolve().parents[2] / "recargar-free-fire-cuba.html"
PUBLIC_URL = "https://tiendaelcastillo.github.io/recargar-free-fire-cuba.html"


class FreeFireGuideSeoTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.html = HTML.read_text(encoding="utf-8")
        cls.hub_html = (HTML.parent / "recargas-juegos-cuba.html").read_text(encoding="utf-8")
        cls.title = re.search(r"<title>(.*?)</title>", cls.html, re.S).group(1)
        cls.h1 = re.findall(r"<h1[^>]*>(.*?)</h1>", cls.html, re.S)
        cls.canonical = re.search(
            r'<link rel="canonical" href="([^"]+)"', cls.html
        ).group(1)
        cls.hreflang = re.search(
            r'<link rel="alternate" hreflang="es-CU" href="([^"]+)"', cls.html
        ).group(1)
        cls.meta = dict(re.findall(
            r'<meta (?:property|name)="([^"]+)" content="([^"]*)"',
            cls.html,
        ))
        cls.links = set(re.findall(r'<a[^>]+href="([^"]+)"', cls.html))
        cls.visible = re.sub(r"<[^>]+>", " ", cls.html)
        cls.visible = " ".join(cls.visible.split()).lower()

    def test_title_targets_diamonds_free_fire_and_cuba(self):
        self.assertEqual(
            self.title,
            "Diamantes Free Fire en Cuba por ID | Tienda El Castillo",
        )

    def test_one_h1_targets_diamonds_free_fire_and_cuba(self):
        self.assertEqual(len(self.h1), 1)
        self.assertEqual(
            self.h1[0],
            "Cómo recargar diamantes de Free Fire desde Cuba por ID",
        )

    def test_canonical_hreflang_and_social_metadata_use_the_short_url(self):
        self.assertEqual(self.canonical, PUBLIC_URL)
        self.assertEqual(self.hreflang, PUBLIC_URL)
        self.assertEqual(self.meta.get("og:url"), PUBLIC_URL)
        self.assertEqual(
            self.meta.get("og:title"),
            "Diamantes Free Fire en Cuba por ID | Tienda El Castillo",
        )
        self.assertEqual(
            self.meta.get("twitter:title"),
            "Diamantes Free Fire en Cuba por ID | Tienda El Castillo",
        )

    def test_guide_links_to_existing_hub_and_mobile_legends_guide(self):
        self.assertIn("./recargas-juegos-cuba.html", self.links)
        self.assertIn("./recargar-mobile-legends-cuba.html", self.links)

    def test_hub_links_to_diamonds_guide_with_descriptive_anchor(self):
        self.assertIn(
            '<a href="./recargar-free-fire-cuba.html">Diamantes Free Fire LATAM por UID</a>',
            self.hub_html,
        )

    def test_guide_keeps_verified_region_and_safe_identifier(self):
        self.assertIn("latam", self.visible)
        self.assertIn("uid", self.visible)
        self.assertIn("contraseña", self.visible)

    def test_mobile_viewport_keeps_browser_zoom_available(self):
        viewport = re.search(r'<meta name="viewport" content="([^"]+)"', self.html).group(1)
        self.assertIn("width=device-width", viewport)
        self.assertNotIn("user-scalable=no", viewport)
        self.assertNotIn("maximum-scale=1", viewport)

    def test_guide_does_not_expose_a_public_price(self):
        self.assertIsNone(
            re.search(r"\b\d[\d.,]*\s*(?:cup|usd)\b", self.visible, re.I)
        )

    def test_guide_preserves_posthog_measurement(self):
        self.assertIn('./assets/posthog.js?v=3', self.html)


if __name__ == "__main__":
    unittest.main()
