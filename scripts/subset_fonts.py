# /// script
# requires-python = ">=3.10"
# dependencies = ["fonttools[woff]==4.69.1"]
# ///
"""Subset the portal typefaces from local originals."""
import argparse
import json
from pathlib import Path
from shutil import copyfile

from fontTools import subset
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
OUT = SRC / "fonts"
LICENSES = ROOT / "public" / "fonts"
MODULES = ROOT / "node_modules"
PIXELS = MODULES / "@fontsource" / "fusion-pixel-12px-proportional-sc"


def make_font(source, name, characters):
    font = TTFont(source, recalcTimestamp=False)
    options = subset.Options()
    options.name_IDs += [0, 8, 9, 11, 13, 14]
    options.layout_features = ["kern", "liga", "palt", "locl"]
    shrink = subset.Subsetter(options)
    shrink.populate(text="".join(sorted(characters)))
    shrink.subset(font)
    # The pixel font's OFL reserves its original name. Give each derived family its own name.
    for key in (1, 3, 4, 6, 16, 18, 21, 25):
        font["name"].removeNames(nameID=key)
    for key in (1, 3, 4, 6):
        font["name"].setName(name.replace(" ", "") if key == 6 else name, key, 3, 1, 0x409)
    font.flavor = "woff2"
    dest = OUT / (name.lower().replace(" ", "-") + ".woff2")
    font.save(dest)
    print(dest.name, len(font.getBestCmap()), "characters,", dest.stat().st_size, "bytes")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("sans", type=Path, help="Google Fonts NotoSansSC[wght].ttf")
    args = parser.parse_args()
    OUT.mkdir(exist_ok=True)
    LICENSES.mkdir(parents=True, exist_ok=True)
    chars = {chr(n) for n in range(32, 127)}
    chars.update("\u00a0‒–—…·“”‘’")
    for file in SRC.rglob("*"):
        if file.suffix in {".ts", ".astro", ".css"}:
            chars.update(file.read_text(encoding="utf-8"))
    essays = json.loads((SRC / "data/essays.json").read_text(encoding="utf-8"))
    for article in essays:
        chars.update(article["station"])
    make_font(next((PIXELS / "files").glob("*.woff2")), "Kunyu Signs", chars)
    for article in essays:
        chars.update(article["title"] + article["summary"] + "".join(article["tags"]))
    make_font(args.sans, "Kunyu Sans", chars)
    copyfile(PIXELS / "LICENSE", LICENSES / "pixel-OFL.txt")
    copyfile(MODULES / "@fontsource-variable/noto-sans-sc/LICENSE", LICENSES / "sans-OFL.txt")


if __name__ == "__main__":
    main()
