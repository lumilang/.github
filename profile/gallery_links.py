"""Every screen picture in the public READMEs opens a page where that screen can be touched.

Reads the READMEs of this checkout and, with --all, those on the main branch of the other public repositories. Fails when a
link names a screen the live gallery does not have, or a picture of a screen has no such link. A site that does not answer is a
warning, not a failure: it says nothing about the links.
"""
import pathlib
import re
import sys
import time
import urllib.error
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parents[1]
HERE = ("README.md", "profile/README.md")
OTHERS = ("lumilang-engine", "lumilang-tools", "lumilang-interfaces", "lumilang-homeassistant")
GALLERY = "https://lumilang.ai/gallery/"
PANEL = "https://lumilang.ai/home-assistant/"


def anchors(page):
    return set(re.findall(r'<section class="room" id="([^"]+)"', page))


def problems(name, text, screens):
    found = [f"{name}: the gallery has no screen #{anchor}"
             for anchor in re.findall(re.escape(GALLERY) + r"#([\w-]+)", text) if anchor not in screens]
    linked = re.sub(r"<a\b[^>]*>.*?</a>", lambda link: check_link(name, link[0], found), text, flags=re.S)
    found += [f"{name}: {picture} has no link to try it" for picture in re.findall(r"images/screens/[\w-]+\.webp|images/home-assistant\.png", linked)]
    return found


def check_link(name, link, found):
    """Take a linked picture out of the text; a screen's file is named after its anchor, with -day or -night for one of its looks."""
    href = re.search(r'href="([^"]*)"', link)
    href = href[1] if href else ""
    for picture in re.findall(r"images/screens/([\w-]+)\.webp", link):
        if href not in (f"{GALLERY}#{picture}", f"{GALLERY}#{re.sub('-(day|night)$', '', picture)}"):
            found.append(f"{name}: the picture {picture} opens {href or 'nothing'}")
    if "images/home-assistant.png" in link and href != PANEL:
        found.append(f"{name}: the Home Assistant panel opens {href or 'nothing'}")
    return ""


def fetch(url):
    for attempt in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "gallery-links"}), timeout=20) as answer:
                return answer.read().decode()
        except (urllib.error.URLError, TimeoutError) as error:
            print(f"::warning::{url}: {error}")
            time.sleep(5 * attempt)
    return None


def main():
    page = fetch(GALLERY)
    if page is None:
        return 0
    screens = anchors(page)
    if not screens:
        print(f"::error::{GALLERY} names no screens: its markup changed, so this check must follow it")
        return 1
    texts = {f".github/{name}": (ROOT / name).read_text(encoding="utf-8") for name in HERE}
    for repository in OTHERS if "--all" in sys.argv else ():
        text = fetch(f"https://raw.githubusercontent.com/lumilang/{repository}/main/README.md")
        if text is not None:
            texts[f"{repository}/README.md"] = text
    found = [problem for name, text in texts.items() for problem in problems(name, text, screens)]
    for problem in found:
        print(f"::error::{problem}")
    print(f"{len(texts)} READMEs, {len(screens)} screens in the gallery, {len(found)} problems")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
