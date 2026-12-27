"""Every screen picture in the public READMEs opens a page where that screen can be touched.

Reads the READMEs of this checkout and, with --all, those on the main branch of the other public repositories. Fails when a link
names a screen the live gallery does not have, when a picture has no link, and when a page is gone. A site that does not answer is
a warning, not a failure: it says nothing about the links.
"""
import http.client
import pathlib
import re
import sys
import time
import urllib.error
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parents[1]
HERE = ("README.md", "profile/README.md")
OTHERS = ("lumilang-engine", "lumilang-tools", "lumilang-interfaces", "lumilang-firmware", "lumilang-homeassistant")
GALLERY = "https://lumilang.ai/gallery/"
PANEL = "https://lumilang.ai/home-assistant/"
NOT_A_SCREEN = re.compile(r"/logo-(?:dark|light)\.svg$|/panels-online\.png$")   # the logo, and a page of Home Assistant
LINK = re.compile(r'<a\b[^>]*?href="([^"]*)"[^>]*>(.*?)</a>|\[(!\[[^\]]*\]\([^)]*\))\]\(([^)]*)\)', re.S)
PICTURE = re.compile(r'<img\b[^>]*?src="([^"]*)"|!\[[^\]]*\]\(([^)\s]*)')


def anchors(page):
    return set(re.findall(r'<section class="room" id="([^"]+)"', page))


def pictures(text):
    return [name for name in (html or markdown for html, markdown in PICTURE.findall(text)) if not NOT_A_SCREEN.search("/" + name)]


def problems(name, text, screens):
    found = [f"{name}: the gallery has no screen #{anchor}"
             for anchor in re.findall(r"lumilang\.ai/gallery/?#([\w-]+)", text) if anchor not in screens]
    for href, html, markdown, target in LINK.findall(text):
        for picture in pictures(html or markdown):
            screen = re.search(r"images/screens/([\w-]+)\.webp$", picture)
            # A screen's file is named after its anchor, with -day or -night for one of its looks.
            allowed = {f"{GALLERY}#{screen[1]}", f"{GALLERY}#{re.sub('-(day|night)$', '', screen[1])}"} if screen else {PANEL}
            if (href or target) not in allowed:
                found.append(f"{name}: {picture} opens {href or target}, not {' or '.join(sorted(allowed))}")
    return found + [f"{name}: {picture} has no link to try it" for picture in pictures(LINK.sub("", text))]


def fetch(url):
    """The page, None when the site does not answer; a page that is gone ends the check."""
    for attempt in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "gallery-links"}), timeout=20) as answer:
                return answer.read().decode()
        except (OSError, http.client.HTTPException) as error:
            if isinstance(error, urllib.error.HTTPError) and error.code in (404, 410):
                sys.exit(f"::error::{url} is gone ({error.code})")
            print(f"::warning::{url}: {error}")
            time.sleep(5 * attempt)
    return None


def main():
    page = fetch(GALLERY)
    fetch(PANEL)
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
