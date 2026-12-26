"""python3 profile/test_gallery_links.py"""
import unittest

from gallery_links import GALLERY, PANEL, anchors, problems

SCREENS = {"house", "controls"}


def picture(name, href):
    return f'<a href="{href}"><img src="images/screens/{name}.webp" alt=""></a>'


class GalleryLinks(unittest.TestCase):
    def test_reads_the_screens_and_not_other_ids(self):
        self.assertEqual(anchors('<main id="main"><section class="room" id="house" x><h2 id="house-name">'), {"house"})

    def test_a_linked_screen_passes(self):
        text = picture("house", GALLERY + "#house") + picture("controls-night", GALLERY + "#controls") + picture("house-day", GALLERY + "#house")
        self.assertEqual(problems("r", text, SCREENS), [])

    def test_an_anchor_the_gallery_lacks_fails(self):
        self.assertEqual(problems("r", picture("boat", GALLERY + "#boat"), SCREENS), ["r: the gallery has no screen #boat"])

    def test_a_picture_that_opens_another_screen_fails(self):
        self.assertEqual(len(problems("r", picture("house", GALLERY + "#controls"), SCREENS)), 1)

    def test_a_picture_without_a_link_fails(self):
        self.assertEqual(len(problems("r", '<img src="images/screens/house.webp">', SCREENS)), 1)

    def test_the_home_assistant_panel_opens_its_page(self):
        image = '<img src="images/home-assistant.png">'
        self.assertEqual(problems("r", f'<a href="{PANEL}">{image}</a>', SCREENS), [])
        self.assertEqual(len(problems("r", f'<a href="{GALLERY}">{image}</a>', SCREENS)), 1)

    def test_markdown_links_and_other_pictures_count_too(self):
        self.assertEqual(problems("r", f"[![x](images/screens/house.webp)]({GALLERY}#house)", SCREENS), [])
        self.assertEqual(len(problems("r", "![x](docs/images/first-screen.png)", SCREENS)), 1)
        self.assertEqual(len(problems("r", '<img src="images/devices.png">', SCREENS)), 1)

    def test_the_logo_needs_no_link(self):
        self.assertEqual(problems("r", '<a href="https://lumilang.ai"><img src="images/logo-light.svg"></a> ![x](docs/images/panels-online.png)', SCREENS), [])


if __name__ == "__main__":
    unittest.main()
