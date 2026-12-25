"""Build the landing-page images from content/landing-images.json (frame -> 360 and 720 wide WebP), the family photos
and the per-page social cards. Run with python3 (needs Pillow) before scripts/build-content.py. Frames are 1206x2622 phone captures; a frame with a
crop_bottom is cut at a card edge and the rest is filled with the frame's own bottom colour, so every asset is the same
phone-shaped 720x1565 (the page template needs no per-image height)."""
import json, os
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "screens" / "landing"
M = json.loads((ROOT / "content" / "landing-images.json").read_text(encoding="utf-8"))
FRAMES = Path(os.environ.get("FF_FRAMES", M["frames_dir"]))
STORY = Path(os.environ.get("FF_STORY", M["story_dir"]))


def phone(frame, crop):
    im = Image.open(FRAMES / (frame + ".png")).convert("RGB")
    w, h = im.size
    if crop and crop < h:
        top = im.crop((0, 0, w, crop))
        edge = top.crop((0, crop - 6, w, crop)).resize((w, 1), Image.Resampling.BOX).filter(ImageFilter.GaussianBlur(40))
        canvas = Image.new("RGB", (w, h))
        canvas.paste(edge.resize((w, h - crop + 6)), (0, crop - 6))
        canvas.paste(top, (0, 0))
        # soften the cut: the last 60 rows fade into the fill
        fade = Image.linear_gradient("L").rotate(180).resize((w, 60))
        seam = canvas.crop((0, crop - 60, w, crop))
        fill = canvas.crop((0, crop, w, crop + 60))
        canvas.paste(Image.composite(seam, fill, fade), (0, crop - 60))
        im = canvas
    return im


def save(im, name, widths, quality=84):
    for width in widths:
        r = im.resize((width, round(im.height * width / im.width)), Image.Resampling.LANCZOS)
        r.save(OUT / f"{name}-{width}.webp", "WEBP", quality=quality, method=6)


def card(slug, title, assets):
    """1200x630 social card: the page's H1 and two of its frames on the brand teal (JPEG, since several scrapers skip WebP)."""
    W, H = 1200, 630
    bg = Image.new("RGB", (W, H), "#0f3038")
    d = ImageDraw.Draw(bg)
    for y in range(H):
        t = y / H
        d.line([(0, y), (W, y)], fill=(int(15 + 20 * t), int(48 + 28 * t), int(56 + 30 * t)))
    font_path = next((p for p in ("/System/Library/Fonts/Supplemental/Arial Bold.ttf", "/System/Library/Fonts/Helvetica.ttc") if Path(p).exists()), None)
    big = ImageFont.truetype(font_path, 58) if font_path else ImageFont.load_default()
    small = ImageFont.truetype(font_path, 30) if font_path else ImageFont.load_default()
    words, lines, cur = title.split(), [], ""
    for w_ in words:
        if d.textlength((cur + " " + w_).strip(), font=big) > 560:
            lines.append(cur); cur = w_
        else:
            cur = (cur + " " + w_).strip()
    lines.append(cur)
    y = 150
    for ln in lines:
        d.text((64, y), ln, font=big, fill="white"); y += 72
    d.text((64, 70), "Feed Flow!", font=small, fill="#8fd3dc")
    d.text((64, H - 80), "Free to download for iPhone", font=small, fill="#cfe9ec")
    x = 690
    for i, a in enumerate(assets[:2]):
        ph = Image.open(OUT / f"{a}-720.webp").convert("RGB")
        ph = ph.resize((300, round(ph.height * 300 / ph.width)), Image.Resampling.LANCZOS).crop((0, 0, 300, 700))
        mask = Image.new("L", ph.size, 0)
        ImageDraw.Draw(mask).rounded_rectangle((0, 0, ph.width, ph.height), 30, fill=255)
        bg.paste(ph, (x + i * 170, 90 + i * 40 - (0 if i == 0 else 0)), mask)
    bg.save(OUT / f"og-{slug}.jpg", "JPEG", quality=86, optimize=True)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for f in M["frames"]:
        save(phone(f["frame"], f.get("crop_bottom")), f["asset"], (360, 720))
        print("frame", f["page"], f["frame"], "->", f["asset"])
    for slug, fam in M["family"].items():
        im = Image.open(STORY / (fam["file"] + ".png")).convert("RGB")
        save(im, fam["asset"], (480, 960), 80)
        print("family", slug, fam["file"])
    titles = json.loads((ROOT / "content" / "landing-pages.json").read_text(encoding="utf-8"))["pages"]
    for p in titles:
        assets = [f["asset"] for f in M["frames"] if f["page"] == p["slug"]]
        card(p["slug"], p["h1"], assets)


if __name__ == "__main__":
    main()
