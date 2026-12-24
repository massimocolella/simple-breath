"""Generate the bitmap fonts used on AMOLED watches from Jost (SIL OFL 1.1).

Usage: python3 tools/generate_fonts.py   (requires Pillow with FreeType)
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
DISPLAY_WIDTHS = {"fr265s": 360, "venu441mm": 390, "fr265": 416, "venu445mm": 454}
TEXT = (
    "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"
    "0123456789 .,:/-·ÀÈÉÌÒÙàèéìòù"
)
# Name: (resource ID, size on a 240 px display, weight, characters)
FONTS = {
    "title": ("Title", 20, 300, TEXT),
    "number": ("Number", 42, 250, "0123456789"),
    "small": ("Small", 14.5, 330, TEXT),
}
SHEET_WIDTH = 256


def bitmap_font(folder, name, size, weight, characters):
    font = ImageFont.truetype(str(ROOT / "tools/Jost.ttf"), size)
    font.set_variation_by_axes([weight])
    ascent, descent = font.getmetrics()
    glyphs = []
    for character in sorted(set(characters)):
        x0, y0, x1, y1 = font.getbbox(character)
        advance = round(font.getlength(character))
        if x1 <= x0 or y1 <= y0:
            glyphs.append((ord(character), Image.new("L", (1, 1)), 0, 0, advance))
            continue
        mask = Image.new("L", (int(x1 - x0), int(y1 - y0)), 0)
        ImageDraw.Draw(mask).text((-x0, -y0), character, font=font, fill=255)
        glyphs.append((ord(character), mask, int(x0), int(y0), advance))

    x, y, row_height = 1, 1, 0
    places = []
    for _, mask, *_ in glyphs:
        if x + mask.width + 1 > SHEET_WIDTH:
            x, y, row_height = 1, y + row_height + 1, 0
        places.append((x, y))
        x += mask.width + 1
        row_height = max(row_height, mask.height)
    height = y + row_height + 1

    sheet = Image.new("L", (SHEET_WIDTH, height), 0)
    lines = [
        f'info face="{name}" size={size} bold=0 italic=0 charset="" unicode=1 '
        "stretchH=100 smooth=1 aa=1 padding=0,0,0,0 spacing=1,1 outline=0",
        f"common lineHeight={ascent + descent} base={ascent} scaleW={SHEET_WIDTH} "
        f"scaleH={height} pages=1 packed=0",
        f'page id=0 file="{name}.png"',
        f"chars count={len(glyphs)}",
    ]
    for (code, mask, x_offset, y_offset, advance), (gx, gy) in zip(glyphs, places):
        sheet.paste(mask, (gx, gy))
        lines.append(
            f"char id={code} x={gx} y={gy} width={mask.width} height={mask.height} "
            f"xoffset={x_offset} yoffset={y_offset} xadvance={advance} page=0 chnl=15"
        )
    sheet.save(folder / f"{name}.png")
    (folder / f"{name}.fnt").write_text("\n".join(lines) + "\n")


def main():
    for device, width in DISPLAY_WIDTHS.items():
        folder = ROOT / f"resources-{device}/fonts"
        folder.mkdir(parents=True, exist_ok=True)
        entries = []
        for name, (identifier, size, weight, characters) in FONTS.items():
            bitmap_font(folder, name, round(size * width / 240), weight, characters)
            entries.append(
                f'    <font id="{identifier}" filename="{name}.fnt" antialias="true" />'
            )
        (folder / "fonts.xml").write_text(
            "<fonts>\n" + "\n".join(entries) + "\n</fonts>\n"
        )


if __name__ == "__main__":
    main()
