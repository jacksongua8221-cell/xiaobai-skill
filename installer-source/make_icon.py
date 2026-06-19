from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


def load_font(size, bold=False):
    candidates = [
        Path("C:/Windows/Fonts/msyhbd.ttc" if bold else "C:/Windows/Fonts/msyh.ttc"),
        Path("C:/Windows/Fonts/segoeuib.ttf" if bold else "C:/Windows/Fonts/segoeui.ttf"),
        Path("C:/Windows/Fonts/arialbd.ttf" if bold else "C:/Windows/Fonts/arial.ttf"),
    ]
    for path in candidates:
        if path.exists():
            return ImageFont.truetype(str(path), size)
    return ImageFont.load_default()


def make_icon(output: Path):
    size = 256
    image = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(image)

    rounded_rect(draw, (18, 18, 238, 238), 44, (20, 184, 166, 255))
    rounded_rect(draw, (34, 42, 222, 214), 24, (255, 255, 255, 245))
    rounded_rect(draw, (52, 62, 204, 96), 10, (17, 24, 39, 255))

    # Small UI layout marks.
    for y in (120, 150, 180):
        rounded_rect(draw, (54, y, 92, y + 18), 7, (20, 184, 166, 255))
        rounded_rect(draw, (108, y, 202, y + 18), 7, (209, 250, 229, 255))

    font_big = load_font(38, bold=True)
    text = "UI"
    tw, th = draw.textsize(text, font=font_big)
    draw.text(((size - tw) / 2, 55 + (32 - th) / 2 - 3), text, font=font_big, fill=(255, 255, 255, 255))

    output.parent.mkdir(parents=True, exist_ok=True)
    image.save(output, sizes=[(256, 256), (128, 128), (64, 64), (32, 32), (16, 16)])


def rounded_rect(draw, box, radius, fill):
    x1, y1, x2, y2 = box
    draw.rectangle((x1 + radius, y1, x2 - radius, y2), fill=fill)
    draw.rectangle((x1, y1 + radius, x2, y2 - radius), fill=fill)
    draw.pieslice((x1, y1, x1 + 2 * radius, y1 + 2 * radius), 180, 270, fill=fill)
    draw.pieslice((x2 - 2 * radius, y1, x2, y1 + 2 * radius), 270, 360, fill=fill)
    draw.pieslice((x1, y2 - 2 * radius, x1 + 2 * radius, y2), 90, 180, fill=fill)
    draw.pieslice((x2 - 2 * radius, y2 - 2 * radius, x2, y2), 0, 90, fill=fill)


if __name__ == "__main__":
    make_icon(Path("xiaobai-ui-skill.ico"))
