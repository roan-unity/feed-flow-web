"""The App Store screenshot set is the one source for the language pages' app screens.

Reads the composed store plates (the same PNGs that are uploaded to App Store Connect) and writes the
slots the language pages use:

    screens/nordic/<slug>-01-{360,720}.webp   the bottle and its countdown   <- store plate 02
    screens/nordic/<slug>-03-{360,720}.webp   the page's share image         <- store plate 01 (the log menu)

    /usr/bin/python3 scripts/sync-store-screens.py [<plates root>] [--all]

<plates root> defaults to ~/Developer/ff-store-v3/specs/launch/store/v4-upload (override: FEEDFLOW_STORE_PLATES).
It holds one folder per App Store locale, each with 1320x2868/NN-name.png. --all also writes every plate of every
store locale to screens/store-set/<locale>/NN-720.webp with a manifest.json (for the media kit; no page uses it yet).

Nothing is drawn or retouched here: resize and a crop of a few pixels so the slot keeps its old size (720x1561)
and no page layout shifts. Run scripts/stamp-assets.py afterwards where a page carries ?v= stamps.
"""
import json
import os
import sys
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
args = [a for a in sys.argv[1:] if not a.startswith("--")]
PLATES = Path(args[0] if args else os.environ.get("FEEDFLOW_STORE_PLATES", Path.home() / "Developer/ff-store-v3/specs/launch/store/v4-upload"))
SIZE = "1320x2868"
SLOT = (720, 1561)
# site language page -> App Store locale
LOCALES = {"da": "da", "de": "de-DE", "es": "es-MX", "fi": "fi", "fr": "fr-FR", "it": "it", "nl": "nl-NL",
           "no": "no", "pl": "pl", "pt": "pt-BR", "sv": "sv"}
SLOTS = {"01": "02", "03": "01"}   # site slot -> store plate number


def plate(locale: str, number: str) -> Path:
    found = sorted((PLATES / locale / SIZE).glob(f"{number}-*.png"))
    if len(found) != 1:
        sys.exit(f"expected one plate {number} for {locale} in {PLATES / locale / SIZE}, found {len(found)}")
    return found[0]


def fit(image: Image.Image, width: int, height: int) -> Image.Image:
    scaled = image.resize((width, round(image.height * width / image.width)), Image.Resampling.LANCZOS)
    top = max(0, (scaled.height - height) // 2)
    return scaled.crop((0, top, width, top + height))


def write(image: Image.Image, target: Path) -> None:
    target.parent.mkdir(parents=True, exist_ok=True)
    image.save(target, "WEBP", quality=80, method=6)
    print(f"{target.relative_to(ROOT)}  {image.width}x{image.height}  {target.stat().st_size // 1024} KB")


for slug, locale in LOCALES.items():
    for slot, number in SLOTS.items():
        source = Image.open(plate(locale, number)).convert("RGB")
        write(fit(source, *SLOT), ROOT / f"screens/nordic/{slug}-{slot}-720.webp")
        write(fit(source, SLOT[0] // 2, round(SLOT[1] / 2)), ROOT / f"screens/nordic/{slug}-{slot}-360.webp")

if "--all" in sys.argv:
    manifest = {}
    for folder in sorted(p for p in PLATES.iterdir() if (p / SIZE).is_dir()):
        manifest[folder.name] = []
        for source in sorted((folder / SIZE).glob("[0-9][0-9]-*.png")):
            name = f"{source.stem[:2]}-720.webp"
            write(fit(Image.open(source).convert("RGB"), *SLOT), ROOT / "screens/store-set" / folder.name / name)
            manifest[folder.name].append({"plate": source.stem, "file": f"/screens/store-set/{folder.name}/{name}"})
    (ROOT / "screens/store-set/manifest.json").write_text(json.dumps(manifest, indent=1) + "\n")
