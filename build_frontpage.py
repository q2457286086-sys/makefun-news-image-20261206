#!/usr/bin/env python3
"""Lay out the front page for Sunday 6 December 2026 (1024x1024).

Reads the photorealistic hero photograph (hero.png) and composes the
page around it: masthead and dateline, lead headline with deck, the
hero photograph with its caption, four secondary stories in two
columns, an IN BRIEF band, and a footer. Every story on the page was
checked against reporting dated 6 December 2026. The output is
deterministic — run it twice and entry.png comes out byte-identical.
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
W, H = 1024, 1024
MARGIN = 36
INK = (26, 26, 26)
PAPER = (247, 243, 234)
RULE = (26, 26, 26)
ACCENT = (138, 31, 31)
MUTED = (90, 86, 78)

# Sources checked for the 6 December 2026 stories, before the page was
# composed: the lead (five tankers ablaze in the Strait of Hormuz) from
# the Revolutionary Guard navy statement as carried by the wires; the
# Reko Diq siege ending from Pakistani officials; the Zaporizhzhia
# reconnection from the IAEA; the Tver chemical-plant strike from the
# Ukrainian military; the Syria meeting request from Israel's letter
# to the UN Security Council. The eight IN BRIEF items were each
# checked against a same-day report before they went on the page.

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_I = "/usr/share/fonts/truetype/noto/NotoSerif-Italic.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


_FONT_CACHE = {}


def font(path, size):
    key = (path, size)
    if key not in _FONT_CACHE:
        _FONT_CACHE[key] = ImageFont.truetype(path, size)
    return _FONT_CACHE[key]


def wrap(draw, text, fnt, width):
    """Greedy word wrap to pixel width."""
    words = text.split(" ")
    fitted = []
    current = ""
    for word in words:
        joined = (current + " " + word).strip()
        if draw.textlength(joined, font=fnt) <= width:
            current = joined
        else:
            if current:
                fitted.append(current)
            current = word
    if current:
        fitted.append(current)
    return fitted


def para(draw, x, y, text, fnt, width, leading, color=INK):
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=color)
        y += leading
    return y


def headline_block(draw, x, y, kicker, head, body, width, head_size=18):
    kick_fnt = font(SANS_B, 12)
    head_fnt = font(SERIF_B, head_size)
    body_fnt = font(SERIF, 13)
    draw.text((x, y), kicker, font=kick_fnt, fill=ACCENT)
    y += 17
    y = para(draw, x, y, head, head_fnt, width, head_size + 5)
    y += 2
    y = para(draw, x, y, body, body_fnt, width, 17)
    return y


def main():
    page = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(page)
    content_w = W - 2 * MARGIN
    x0 = MARGIN

    # --- masthead ---
    f_mast = font(SERIF_B, 62)
    title = "THE WORLD TODAY"
    tw = d.textlength(title, font=f_mast)
    d.text(((W - tw) / 2, 22), title, font=f_mast, fill=INK)
    d.line([(x0, 102), (W - MARGIN, 102)], fill=RULE, width=3)
    d.line([(x0, 106), (W - MARGIN, 106)], fill=RULE, width=1)
    f_date = font(SANS_B, 14)
    d.text((x0, 114), "SUNDAY, 6 DECEMBER 2026", font=f_date, fill=INK)
    right = "THE WORLD IN ONE PAGE"
    d.text((W - MARGIN - d.textlength(right, font=f_date), 114), right,
           font=f_date, fill=INK)

    # --- lead kicker + headline + deck ---
    y = 146
    f_kick = font(SANS_B, 13)
    d.text((x0, y), "STRAIT OF HORMUZ  ·  LEAD STORY", font=f_kick,
           fill=ACCENT)
    y += 24
    y = para(d, x0, y, "FIVE OIL TANKERS ABLAZE AFTER BLASTS IN STRAIT OF HORMUZ",
             font(SERIF_B, 34), content_w, 41)
    y += 4
    y = para(d, x0, y,
             "Five oil tankers explode and catch fire in the Strait of Hormuz, "
             "Iran's Revolutionary Guard navy says, in the worst shipping attack "
             "on the world's busiest oil waterway in years.",
             font(SERIF_I, 16), content_w, 21, color=(52, 50, 46))
    y += 4

    # --- hero photograph ---
    hero = Image.open(HERE / "hero.png").convert("RGB")
    hw, hh = 952, 232
    # centre-crop to the target aspect, favouring the upper third so the
    # burning tankers and smoke stay in frame
    scale = max(hw / hero.width, hh / hero.height)
    nw, nh = int(hero.width * scale + 0.5), int(hero.height * scale + 0.5)
    hero = hero.resize((nw, nh), Image.LANCZOS)
    top = max(0, int((nh - hh) * 0.35))
    hero = hero.crop(((nw - hw) // 2, top, (nw - hw) // 2 + hw, top + hh))
    page.paste(hero, (x0, y))
    d.rectangle([x0, y, x0 + hw - 1, y + hh - 1], outline=RULE, width=1)
    y += hh + 5
    y = para(d, x0, y,
             "Burning oil tankers in the Strait of Hormuz after explosions "
             "that set five vessels ablaze.",
             font(SERIF_I, 13), content_w, 17, color=MUTED)
    y += 4
    d.line([(x0, y), (W - MARGIN, y)], fill=RULE, width=2)
    y += 8

    # --- secondary stories, two columns ---
    col_w = (content_w - 24) // 2
    left = [
        ("MIDDLE EAST", "Reko Diq siege ends as militants killed, hostages dead",
         "The siege at the Reko Diq mine in Pakistan ends with all the "
         "militants killed and eight hostages dead."),
        ("UKRAINE", "Kyiv strikes chemical plant in Russia's Tver region",
         "Ukraine hits a chemical plant in the Tver region, one of its "
         "deepest strikes into Russian territory."),
    ]
    right = [
        ("UKRAINE", "Zaporizhzhia nuclear plant back on the grid, IAEA says",
         "The Zaporizhzhia nuclear power plant is reconnected to the grid "
         "after losing external power, the IAEA confirms."),
        ("MIDDLE EAST", "Israel seeks emergency UN meeting on Syria",
         "Israel asks the UN Security Council to meet urgently over the "
         "situation in Syria."),
    ]
    y_left = y
    for kicker, head, body in left:
        y_left = headline_block(d, x0, y_left, kicker, head, body, col_w)
        y_left += 8
    y_right = y
    for kicker, head, body in right:
        y_right = headline_block(d, x0 + col_w + 24, y_right, kicker, head,
                                 body, col_w)
        y_right += 8
    y = max(y_left, y_right) + 2
    d.line([(x0, y), (W - MARGIN, y)], fill=RULE, width=2)
    y += 8

    # --- IN BRIEF band ---
    f_brief_h = font(SANS_B, 13)
    d.text((x0, y), "IN BRIEF", font=f_brief_h, fill=ACCENT)
    y += 20
    briefs = [
        "F-16 fighter downed over the Strait of Hormuz.",
        "Australia braces for 40°C heat and bushfire danger.",
        "OpenAI and Anthropic add encryption safeguards against AI attacks.",
        "Hegseth urges a $1.5 trillion Pentagon budget.",
        "Gaza storm leaves 220,000 Palestinians exposed.",
        "Mangione apologises: 'I am not a hero'.",
        "Lula has skin lesion removed in routine procedure.",
        "MI6 warns of Russian sabotage across Europe.",
    ]
    f_brief = font(SERIF, 13)
    half = (len(briefs) + 1) // 2
    top = y
    end = y
    for col, items in enumerate((briefs[:half], briefs[half:])):
        cy = top
        cx = x0 + col * (col_w + 24)
        for item in items:
            cy = para(d, cx + 12, cy, item, f_brief, col_w - 12, 17)
            d.ellipse([cx, cy - 13, cx + 5, cy - 8], fill=ACCENT)
            cy += 3
        end = max(end, cy)
    y = end + 6
    d.line([(x0, y), (W - MARGIN, y)], fill=RULE, width=1)
    y += 8
    f_foot = font(SANS, 11)
    foot = "Stories checked against reports dated 6 December 2026  ·  The World Today"
    d.text((x0, y), foot, font=f_foot, fill=MUTED)

    out = HERE / "entry.png"
    page.save(out, "PNG", optimize=True)
    print(f"wrote {out} {page.size} {out.stat().st_size} bytes")


if __name__ == "__main__":
    main()
