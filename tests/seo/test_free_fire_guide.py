from html.parser import HTMLParser
from pathlib import Path
import unittest


PAGE = Path(__file__).resolve().parents[2] / "recargar-free-fire-cuba.html"


class GuideParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.title_parts = []
        self.h1_parts = []
        self.h1_count = 0
        self.meta = {}
        self.canonical = None
        self.links = []
        self.body_parts = []
        self.capture = None
        self.capture_parts = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "h1":
            self.h1_count += 1
            self.capture = "h1"
            self.capture_parts = []
        elif tag == "title":
            self.capture = "title"
            self.capture_parts = []
        elif tag == "meta":
            key = attrs.get("property") or attrs.get("name")
            if key:
                self.meta[key] = attrs.get("content", "")
        elif tag == "link" and attrs.get("rel") == "canonical":
            self.canonical = attrs.get("href")
        elif tag == "a":
            self.links.append(attrs.get("href", ""))

    def handle_data(self, data):
        if self.capture:
            self.capture_parts.append(data)
        self.body_parts.append(data)

    def handle_endtag(self, tag):
        if tag == "h1" and self.capture == "h1":
            self.h1_parts.append(" ".join(self.capture_parts).strip())
            self.capture = None
        elif tag == "title" and self.capture == "title":
            self.title_parts.append(" ".join(self.capture_parts).strip())
            self.capture = None

    @property
    def title(self):
        return " ".join(self.title_parts).strip()

    @property
    def h1(self):
        return " ".join(self.h1_parts).strip()

    @property
    def body_text(self):
        return " ".join(" ".join(self.body_parts).split())


class FreeFireGuideSeoTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.parser = GuideParser()
        cls.parser.feed(PAGE.read_text(encoding="utf-8"))

    def test_title_targets_diamonds_free_fire_and_cuba(self):
        self.assertEqual(
            self.parser.title,
            "Diamantes Free Fire en Cuba por ID | Tienda El Castillo",
        )

    def test_one_h1_targets_diamonds_free_fire_and_cuba(self):
        self.assertEqual(self.parser.h1_count, 1)
        self.assertEqual(
            self.parser.h1,
            "Cómo recargar diamantes de Free Fire desde Cuba por ID",
        )

    def test_canonical_and_open_graph_use_the_short_public_url(self):
        public_url = (
            "https://tiendaelcastillo.github.io/recargar-free-fire-cuba.html"
        )
        self.assertEqual(self.parser.canonical, public_url)
        self.assertEqual(self.parser.meta.get("og:url"), public_url)
        self.assertEqual(self.parser.meta.get("og:title"),
                         "Diamantes Free Fire en Cuba por ID | Tienda El Castillo")

    def test_guide_links_to_hub_payment_and_order_status(self):
        self.assertIn("./recargas-juegos-cuba.html", self.parser.links)
        self.assertIn("./como-pagar-recargas-juegos-cuba.html", self.parser.links)
        self.assertIn("./consultar-estado-recarga-cuba.html", self.parser.links)

    def test_guide_keeps_verified_region_and_safe_identifier(self):
        body = self.parser.body_text.lower()
        self.assertIn("latam", body)
        self.assertIn("uid", body)
        self.assertIn("contraseña", body)

    def test_guide_does_not_expose_a_public_price(self):
        tokens = self.parser.body_text.upper().split()
        for index, token in enumerate(tokens):
            if token.rstrip(".,:") in {"CUP", "USD"} and index:
                self.assertFalse(
                    any(character.isdigit() for character in tokens[index - 1]),
                    "La guía pública no debe revelar precios ni importes.",
                )


if __name__ == "__main__":
    unittest.main()
