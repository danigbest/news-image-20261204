#!/usr/bin/env python3
"""Render the 4 December 2026 world-news poster: one newspaper page.

Draws a one-page broadsheet front page ("THE WORLD") with PIL, using
only system fonts. Output: output/entry.png, 1024x1024, under 1 MiB.
Run: python3 render.py
"""

import os
import textwrap

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 34
PAPER = (253, 252, 246)
INK = (17, 17, 17)
GREY = (90, 88, 80)
RED = (163, 22, 33)
BLUE = (28, 58, 110)
RULE = (60, 58, 52)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


SERIF_B = "DejaVuSerif-Bold.ttf"
SERIF = "DejaVuSerif.ttf"
SANS = "DejaVuSans.ttf"
SANS_B = "DejaVuSans-Bold.ttf"


def wrap(draw, text, fnt, width):
    """Greedy word wrap returning a list of lines that fit `width` px."""
    lines = []
    for para in text.split("\n"):
        words = para.split()
        cur = ""
        for word in words:
            trial = (cur + " " + word).strip()
            if draw.textlength(trial, font=fnt) <= width:
                cur = trial
            else:
                if cur:
                    lines.append(cur)
                cur = word
        if cur:
            lines.append(cur)
    return lines


def draw_wrapped(draw, x, y, text, fnt, width, fill=INK, leading=1.28):
    lines = wrap(draw, text, fnt, width)
    lh = int(fnt.size * leading)
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += lh
    return y


def text_h(draw, text, fnt, width, leading=1.28):
    return len(wrap(draw, text, fnt, width)) * int(fnt.size * leading)


def rule(draw, x0, x1, y, width=1, fill=RULE):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


# ---------------------------------------------------------------- stories

LEADS = [
    {
        "kicker": "INDIA  •  PARLIAMENT",
        "head": "Parliament passes women's reservation bills",
        "deck": "Both Houses clear the Constitution (132nd Amendment) Bill, the "
                "Delimitation Bill and territory laws, paving the way for reserved "
                "seats for women in legislatures.",
    },
    {
        "kicker": "UKRAINE  •  KYIV",
        "head": "Missile hits Kyiv shopping centre; four killed",
        "deck": "A strike on a mall in the Obolon district sets the roof ablaze, "
                "after two days of heavy Russian attacks on the capital that "
                "have killed and injured dozens.",
    },
]

CARDS = [
    {
        "kicker": "SUDAN",
        "head": "UAE quits the Quad on Sudan",
        "deck": "Abu Dhabi leaves the US-led mediation group over its ceasefire "
                "approach; Khartoum welcomes the exit and urges an end to "
                "interference.",
    },
    {
        "kicker": "UNITED STATES  •  TECH",
        "head": "Senators grill Nvidia chief over China chips",
        "deck": "Jensen Huang is pressed on whether AI chips were smuggled into "
                "China; senators say he endangered national security.",
    },
    {
        "kicker": "CLIMATE",
        "head": "Strongest El Niño on record set to peak",
        "deck": "The UN says the current El Niño is the strongest ever recorded, "
                "peaking in December–January and lasting into 2027 — as France "
                "logs its hottest year.",
    },
]

GROUPS = [
    ("ASIA-PACIFIC", [
        ("Quake shakes Turkey", "A magnitude 5.5 earthquake strikes Çorum province."),
        ("Nepal flood toll rises", "August floods now blamed for 5,366 deaths; 3,915 missing declared dead."),
        ("Aid for Bangladesh schools", "Asian Development Bank approves a $350m education package."),
        ("Gukesh holds game seven", "The world champion draws with Sindarov in Geneva."),
        ("Seoul bets on electric", "South Korea launches an EV plan targeting 2m cars a year by 2030."),
        ("A proof, a prize puzzle", "An AI-assisted proof of the Riemann Hypothesis raises questions over the $1m prize."),
        ("Indonesia fights graft", "Anti-graft body marks World Anti-Corruption Day in five provinces."),
    ]),
    ("MIDDLE EAST", [
        ("Gaza force approved", "Israel approves a limited international stabilisation force deployment."),
        ("UN report on Lebanon", "Investigators say Israel likely committed crimes against humanity."),
        ("Churches set alight", "Israeli settlers set fire to churches in the occupied West Bank."),
        ("Naval chief killed", "Syria says a naval chief died in a Saudi exercise; Houthis claim the attack."),
    ]),
    ("EUROPE", [
        ("EVs pass hybrids", "Electric cars outsell hybrids in Germany's November boom."),
        ("Asylum bill warning", "UK refugee body says new rules could cost taxpayers nearly £1bn."),
        ("Nobel committee row", "Norway's ruling party moves to axe the Peace Prize committee chief."),
    ]),
    ("THE AMERICAS", [
        ("Carney drops 2030 goal", "Canada's PM concedes the climate target and shifts to an investment-led plan."),
        ("González to return", "Venezuela's opposition leader Edmundo González to come home after two years in exile."),
        ("Quebec freezes pay", "Parti Québécois moves to freeze politicians' salaries; court hands Vachon to the Liberals by 10 votes."),
    ]),
    ("AFRICA", [
        ("UN seeks $2.8bn", "Appeal to fight hunger and famine risk in the Horn of Africa."),
        ("Boat capsizes", "Migrant boat sinks off Mauritania; the UN says more than 100 are feared dead."),
        ("Abiy for president", "Ethiopia's ruling party backs a plan for PM Abiy to become president."),
    ]),
    ("SCIENCE & MARKETS", [
        ("Robots get rules", "China moves to regulate relationships between humans and robots."),
    ]),
]

FOOTER = ("All stories first reported on Friday 4 December 2026, from the morning wires "
          "and the world press  •  THE WORLD — one day, one page")


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    x0, x1 = MARGIN, W - MARGIN

    # ---- masthead ------------------------------------------------------
    y = 26
    mast = font(SERIF_B, 96)
    title = "THE WORLD"
    tw = d.textlength(title, font=mast)
    d.text(((W - tw) / 2, y), title, font=mast, fill=INK)
    y += 108
    rule(d, x0, x1, y, width=3)
    y += 8
    rule(d, x0, x1, y, width=1)
    y += 12
    f_date = font(SANS_B, 21)
    f_tag = font(SANS, 17)
    d.text((x0, y), "FRIDAY, 4 DECEMBER 2026", font=f_date, fill=RED)
    tag = "THE DAY'S WORLD NEWS — IN ONE PAGE"
    d.text((x1 - d.textlength(tag, font=f_tag), y + 2), tag, font=f_tag, fill=GREY)
    y += 34
    rule(d, x0, x1, y, width=3)

    # ---- lead stories: two columns --------------------------------------
    y += 16
    col_w = (x1 - x0 - 28) // 2
    lead_top = y
    lead_bottom = lead_top
    for i, story in enumerate(LEADS):
        cx = x0 + i * (col_w + 28)
        cy = lead_top
        f_kick = font(SANS_B, 15)
        d.text((cx, cy), story["kicker"], font=f_kick, fill=RED)
        cy += 24
        f_head = font(SERIF_B, 31)
        cy = draw_wrapped(d, cx, cy, story["head"], f_head, col_w, leading=1.12)
        cy += 6
        f_deck = font(SANS, 16)
        cy = draw_wrapped(d, cx, cy, story["deck"], f_deck, col_w, leading=1.32)
        lead_bottom = max(lead_bottom, cy)
    y = lead_bottom + 12
    rule(d, x0, x1, y, width=1)
    y += 14

    # ---- three cards ------------------------------------------------------
    card_w = (x1 - x0 - 2 * 24) // 3
    card_top = y
    card_bottom = card_top
    for i, story in enumerate(CARDS):
        cx = x0 + i * (card_w + 24)
        cy = card_top
        f_kick = font(SANS_B, 13)
        d.text((cx, cy), story["kicker"], font=f_kick, fill=BLUE)
        cy += 21
        f_head = font(SERIF_B, 21)
        cy = draw_wrapped(d, cx, cy, story["head"], f_head, card_w, leading=1.15)
        cy += 5
        f_deck = font(SANS, 14)
        cy = draw_wrapped(d, cx, cy, story["deck"], f_deck, card_w, leading=1.3)
        card_bottom = max(card_bottom, cy)
        if i < 2:
            d.line([(cx + card_w + 12, card_top), (cx + card_w + 12, card_bottom)],
                   fill=(200, 198, 188), width=1)
    y = card_bottom + 12
    rule(d, x0, x1, y, width=2)
    y += 12

    # ---- region grid: three columns ---------------------------------------
    grid_top = y
    grid_bottom = H - 44
    col_w = (x1 - x0 - 2 * 20) // 3
    # seven items per column, groups split across columns as listed
    columns = (GROUPS[:1], GROUPS[1:3], GROUPS[3:])
    for col_i, groups in enumerate(columns):
        cx = x0 + col_i * (col_w + 20)
        cy = grid_top
        for name, items in groups:
            f_g = font(SANS_B, 13)
            d.text((cx, cy), name, font=f_g, fill=RED)
            cy += 19
            rule(d, cx, cx + col_w, cy, width=1, fill=(180, 178, 168))
            cy += 7
            for head, deck in items:
                f_h = font(SANS_B, 14)
                f_d = font(SANS, 12)
                hh = text_h(d, head, f_h, col_w, leading=1.15)
                dh = text_h(d, deck, f_d, col_w, leading=1.25)
                if cy + hh + dh > grid_bottom:
                    break
                cy = draw_wrapped(d, cx, cy, head, f_h, col_w, leading=1.15)
                cy = draw_wrapped(d, cx, cy, deck, f_d, col_w, fill=GREY, leading=1.25)
                cy += 6
            cy += 6
    y = grid_bottom

    # ---- footer ------------------------------------------------------------
    rule(d, x0, x1, y + 6, width=1)
    f_f = font(SANS, 12)
    fw = d.textlength(FOOTER, font=f_f)
    d.text(((W - fw) / 2, y + 12), FOOTER, font=f_f, fill=GREY)

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.png")
    img.save(path, "PNG", optimize=True)
    print(path, img.size, os.path.getsize(path), "bytes")


if __name__ == "__main__":
    main()
