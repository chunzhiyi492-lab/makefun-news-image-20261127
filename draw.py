#!/usr/bin/env python3
"""Draw the 27 November 2026 world-news front page.

Renders a single 1024x1024 newspaper-style infographic with Pillow:
a navy masthead, a 2x3 grid of story cards, an ALSO strip and a footer.
Fully deterministic: no randomness, no clock, no network. Running this
script twice produces byte-identical output.
"""

from PIL import Image, ImageColor, ImageDraw, ImageFont

FONT_DIR = "/usr/share/fonts/truetype/dejavu"

SIZE = 1024
PAPER = "#F7F2E7"
NAVY = "#14213D"
GOLD = "#E8A33D"
INK = "#1A1A1A"
BODY_GRAY = "#3A3A3A"
MUTED_GRAY = "#6B6B6B"
SUBTITLE_GRAY = "#D8DDE8"

TITLE = "THE WORLD IN ONE IMAGE"
DATE_LINE = "FRIDAY, 27 NOVEMBER 2026"
SUBTITLE = "Six stories that defined the day"
FOOTER = ("27 NOVEMBER 2026  \u2022  Sources: Reuters / BBC / Al Jazeera / WSJ"
          "  \u2022  Original infographic")
ALSO_ITEMS = ("Depardieu to stand trial  \u2022  Houthis hit Saudi ports"
              "  \u2022  Thanksgiving parade postponed")

# (kicker, accent colour, headline, summary)
STORIES = [
    ("KUWAIT \u2022 CONFLICT", "#A61C2E",
     "Drone attack in Kuwait kills two Italians",
     "Kuwait blames Iran for the strike on an air-defence site; "
     "Tehran denies any role."),
    ("EUROPE \u2022 BUDGET", "#1D4ED8",
     "EU leaders split over budget and Ukraine loan",
     "Leaders in Brussels fail to agree on the long-term budget "
     "and a $49bn loan for Kyiv."),
    ("THAILAND \u2022 FIRE", "#A63D2F",
     "Blast and fire at Bangkok oil depot",
     "An explosion and fire at an oil depot force evacuations; "
     "several people are injured."),
    ("BRITAIN \u2022 DEFENCE", "#166534",
     "UK calls up reservists for first time since Cold War",
     "London mobilises its reserve forces amid the growing "
     "threat from Russia."),
    ("GAZA \u2022 CONFLICT", "#7C3AED",
     "Israeli strike kills Hamas official and family",
     "A strike in Gaza kills a senior Hamas security official, "
     "his wife and children."),
    ("MYANMAR \u2022 COURTS", "#0F766E",
     "Myanmar rejects parts of ICJ genocide ruling",
     "Naypyidaw says it will not comply with parts of the "
     "court's genocide ruling."),
]


def load_font(name, size):
    return ImageFont.truetype(f"{FONT_DIR}/{name}", size)


def wrap_text(draw, text, font, max_width):
    """Greedy word wrap; returns a list of lines that fit max_width."""
    lines = []
    for paragraph in text.split("\n"):
        words = paragraph.split()
        if not words:
            lines.append("")
            continue
        current = words[0]
        for word in words[1:]:
            trial = current + " " + word
            if draw.textlength(trial, font=font) <= max_width:
                current = trial
            else:
                lines.append(current)
                current = word
        lines.append(current)
    return lines


def draw_wire_globe(img, draw, centre, radius, colour, width=3):
    """Gold wireframe globe: outer circle, two ellipses, one tilted meridian."""
    cx, cy = centre
    box = [cx - radius, cy - radius, cx + radius, cy + radius]
    draw.ellipse(box, outline=colour, width=width)
    flat = radius // 2 - 4
    draw.ellipse([cx - radius, cy - flat, cx + radius, cy + flat],
                 outline=colour, width=width)
    draw.ellipse([cx - flat, cy - radius, cx + flat, cy + radius],
                 outline=colour, width=width)
    draw.line([cx - radius, cy, cx + radius, cy], fill=colour, width=width)
    # One more meridian, tilted 45 degrees: drawn tall on its own layer,
    # rotated, then pasted so the globe reads as a sphere, not a flat disc.
    side = 2 * radius + 8
    layer = Image.new("RGBA", (side, side), (0, 0, 0, 0))
    layer_draw = ImageDraw.Draw(layer)
    rgba = ImageColor.getrgb(colour) + (255,)
    layer_draw.ellipse([side // 2 - flat, 4, side // 2 + flat, side - 4],
                       outline=rgba, width=width)
    layer = layer.rotate(45, resample=Image.BICUBIC,
                         center=(side // 2, side // 2))
    img.paste(layer, (cx - side // 2, cy - side // 2), layer)


def draw_story_card(draw, origin, story):
    """One 478x212 white card with an accent bar, kicker, headline, summary."""
    x, y = origin
    card_w, card_h = 478, 212
    kicker, accent, headline, summary = story

    draw.rounded_rectangle([x, y, x + card_w, y + card_h],
                           radius=10, fill="white")
    # Accent bar across the top; square off its bottom corners by
    # painting a plain rectangle over the rounded lower half.
    draw.rounded_rectangle([x, y, x + card_w, y + 10],
                           radius=5, fill=accent)
    draw.rectangle([x, y + 5, x + card_w, y + 10], fill=accent)

    pad = 18
    inner_w = card_w - 2 * pad
    kicker_font = load_font("DejaVuSans-Bold.ttf", 19)
    headline_font = load_font("DejaVuSerif-Bold.ttf", 28)
    summary_font = load_font("DejaVuSans.ttf", 18)

    draw.text((x + pad, y + 26), kicker, font=kicker_font,
              fill=accent, anchor="la")

    head_lines = wrap_text(draw, headline, headline_font, inner_w)[:2]
    cursor = y + 54
    for line in head_lines:
        draw.text((x + pad, cursor), line, font=headline_font,
                  fill=INK, anchor="la")
        cursor += 34

    summary_lines = wrap_text(draw, summary, summary_font, inner_w)[:3]
    cursor += 6
    for line in summary_lines:
        draw.text((x + pad, cursor), line, font=summary_font,
                  fill=BODY_GRAY, anchor="la")
        cursor += 23


def draw_page():
    img = Image.new("RGB", (SIZE, SIZE), PAPER)
    draw = ImageDraw.Draw(img)

    # --- Masthead -------------------------------------------------------
    draw.rectangle([0, 0, SIZE, 148], fill=NAVY)
    draw.rectangle([0, 148, SIZE, 152], fill=GOLD)

    title_font = load_font("DejaVuSerif-Bold.ttf", 48)
    draw.text((24, 16), TITLE, font=title_font, fill="white", anchor="la")
    draw_wire_globe(img, draw, (928, 74), 44, GOLD)

    date_font = load_font("DejaVuSans-Bold.ttf", 30)
    draw.text((24, 72), DATE_LINE, font=date_font, fill=GOLD, anchor="la")

    subtitle_font = load_font("DejaVuSerif.ttf", 24)
    draw.text((24, 110), SUBTITLE, font=subtitle_font,
              fill=SUBTITLE_GRAY, anchor="la")

    # --- Story grid -----------------------------------------------------
    gap = 18
    top = 168
    for row in range(3):
        for col in range(2):
            idx = row * 2 + col
            origin = (24 + col * (478 + gap), top + row * (212 + gap))
            draw_story_card(draw, origin, STORIES[idx])

    # --- ALSO strip ------------------------------------------------------
    also_y = 856
    draw.rounded_rectangle([24, also_y, SIZE - 24, also_y + 48],
                           radius=12, fill=NAVY)
    also_label = load_font("DejaVuSans-Bold.ttf", 20)
    draw.text((40, also_y + 14), "ALSO", font=also_label,
              fill=GOLD, anchor="la")
    also_font = load_font("DejaVuSans.ttf", 18)
    draw.text((120, also_y + 15), ALSO_ITEMS, font=also_font,
              fill="white", anchor="la")

    # --- Footer ----------------------------------------------------------
    footer_font = load_font("DejaVuSans.ttf", 16)
    draw.text((24, 926), FOOTER, font=footer_font, fill=MUTED_GRAY,
              anchor="la")

    return img


if __name__ == "__main__":
    page = draw_page()
    page.save("entry.png", format="PNG", optimize=True)
    print("wrote entry.png")
