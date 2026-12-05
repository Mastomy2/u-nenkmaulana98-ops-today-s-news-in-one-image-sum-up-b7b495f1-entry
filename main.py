#!/usr/bin/env python3
"""The Sunday Globe — one-page newspaper front page for Sunday 6 December 2026.

Renders a 1024x1024 PNG summing up the world news of Sunday 6 December 2026
(UTC) and writes it to $MAKEFUN_OUTPUT_DIR/entry.png (default /output).

Every story on the page was verified against a named source and is dated
6 December 2026; see NEWS.md for the source log. Items from other days
(Hadjar's pole on Saturday, Gambia voting on Saturday, the chess draw on
Thursday) are labelled with their real day, never presented as today's news.

Standard library + Pillow only. No network. Deterministic output.
"""

import os
import textwrap

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (26, 26, 26)
RED = (163, 22, 33)
NAVY = (31, 58, 95)
GREY = (90, 86, 78)
RULE = (26, 26, 26)
CARD = (255, 252, 246)
SKY = (214, 232, 240)
GRASS = (122, 158, 96)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap returning a list of lines that fit `width` px."""
    lines = []
    for para in text.split("\n"):
        line = ""
        for word in para.split(" "):
            trial = (line + " " + word).strip()
            if draw.textlength(trial, font=fnt) <= width:
                line = trial
            else:
                if line:
                    lines.append(line)
                line = word
        if line:
            lines.append(line)
    return lines


def para(draw, xy, text, fnt, width, fill=INK, leading=None):
    """Draw wrapped paragraph; return y just below the last line."""
    x, y = xy
    leading = leading or int(fnt.size * 1.32)
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def kicker(draw, x, y, text, color=RED):
    f = font(SANS_B, 19)
    draw.text((x, y), text, font=f, fill=color)
    return y + 26


def source_line(draw, x, y, text):
    f = font(SANS, 15)
    draw.text((x, y), text, font=f, fill=GREY)
    return y + 20


# ---------------------------------------------------------------- scenes
def scene_ballot(d, x, y, w, h):
    """Ballot box with a hand dropping a ballot; sun behind."""
    d.ellipse([x + w - 78, y + 6, x + w - 6, y + 78], fill=(244, 196, 66),
              outline=INK, width=2)
    d.rectangle([x + 30, y + h - 96, x + w - 30, y + h - 14], fill=NAVY,
                outline=INK, width=2)
    d.rectangle([x + 18, y + h - 116, x + w - 18, y + h - 96], fill=NAVY,
                outline=INK, width=2)
    d.rectangle([x + w // 2 - 34, y + h - 112, x + w // 2 + 34, y + h - 100],
                fill=PAPER)
    d.text((x + 52, y + h - 88), "VOTE", font=font(SANS_B, 26), fill=(255, 255, 255))
    # ballot slip going in
    d.polygon([(x + w // 2 - 26, y + 62), (x + w // 2 + 26, y + 62),
               (x + w // 2 + 18, y + h - 112), (x + w // 2 - 18, y + h - 112)],
              fill=(255, 255, 255), outline=INK)
    d.line([(x + w // 2 - 16, y + 78), (x + w // 2 + 12, y + 78)], fill=RED, width=3)
    d.line([(x + w // 2 - 16, y + 92), (x + w // 2 + 12, y + 92)], fill=GREY, width=3)
    # check mark on the slip
    d.line([(x + w // 2 - 22, y + 66), (x + w // 2 - 12, y + 76),
            (x + w // 2 + 8, y + 58)], fill=RED, width=4)


def scene_marbles(d, x, y, w, h):
    """Gambia's marble vote: coloured drums and marbles (fits 132x116)."""
    d.ellipse([x + 8, y + 6, x + 60, y + 58], fill=(244, 196, 66),
              outline=INK, width=2)
    for i, col in enumerate([(163, 22, 33), (31, 58, 95)]):
        bx = x + 6 + i * 66
        d.rectangle([bx, y + h - 62, bx + 56, y + h - 6], fill=col,
                    outline=INK, width=2)
        d.ellipse([bx - 3, y + h - 72, bx + 59, y + h - 52], fill=col,
                  outline=INK, width=2)
        d.ellipse([bx + 18, y + h - 96, bx + 38, y + h - 76],
                  fill=(240, 240, 240), outline=INK, width=2)
        d.text((bx + 22, y + h - 48), str(i + 1), font=font(SANS_B, 20),
               fill=(255, 255, 255))


def scene_hanoi(d, x, y, w, h):
    """Hanoi skyline: temple roof, tower, sun (fits 132x116)."""
    d.ellipse([x + w - 52, y + 4, x + w - 6, y + 50], fill=(244, 196, 66),
              outline=INK, width=2)
    # tower
    d.rectangle([x + 6, y + 44, x + 30, y + h - 8], fill=NAVY, outline=INK, width=2)
    d.polygon([(x + 2, y + 44), (x + 34, y + 44), (x + 18, y + 24)],
              fill=RED, outline=INK)
    # temple roof
    d.polygon([(x + 38, y + h - 52), (x + w - 4, y + h - 52),
               (x + w - 20, y + h - 76), (x + 54, y + h - 76)],
              fill=RED, outline=INK)
    d.rectangle([x + 52, y + h - 52, x + w - 18, y + h - 8], fill=(233, 220, 196),
                outline=INK, width=2)
    d.rectangle([x + w // 2 - 2, y + h - 34, x + w // 2 + 16, y + h - 8],
                fill=NAVY, outline=INK, width=2)


def scene_racecar(d, x, y, w, h):
    """Open-wheel race car on a track (fits 132x116)."""
    d.rectangle([x, y + h - 30, x + w, y + h - 10], fill=(90, 90, 90))
    d.line([(x + 8, y + h - 20), (x + w - 8, y + h - 20)], fill=(255, 255, 255),
           width=3)
    # rear wing + body
    d.rectangle([x + 4, y + 46, x + 24, y + 58], fill=RED, outline=INK, width=2)
    d.polygon([(x + 24, y + 52), (x + w - 44, y + 52), (x + w - 78, y + 76),
               (x + 24, y + 76)], fill=RED, outline=INK)
    d.polygon([(x + w - 78, y + 76), (x + w - 22, y + 76), (x + w - 10, y + 58),
               (x + w - 62, y + 58)], fill=(200, 30, 45), outline=INK)
    # cockpit + halo
    d.ellipse([x + w // 2 - 8, y + 34, x + w // 2 + 22, y + 54], outline=INK, width=3)
    d.ellipse([x + w // 2, y + 40, x + w // 2 + 14, y + 52], fill=INK)
    # wheels
    for wx in (x + 30, x + w - 58):
        d.ellipse([wx, y + 60, wx + 34, y + 94], fill=INK, outline=(60, 60, 60),
                  width=2)
        d.ellipse([wx + 9, y + 69, wx + 25, y + 85], fill=(200, 200, 200),
                  outline=INK, width=2)
    d.text((x + 4, y + 6), "1:23.956", font=font(SANS_B, 20), fill=NAVY)


def scene_football(d, x, y, w, h):
    """Football on grass with goal posts."""
    d.rectangle([x, y + h - 26, x + w, y + h - 8], fill=GRASS)
    d.line([(x + 14, y + 18), (x + 14, y + h - 26)], fill=(255, 255, 255), width=5)
    d.line([(x + 14, y + 18), (x + w - 14, y + 18)], fill=(255, 255, 255), width=5)
    d.line([(x + w - 14, y + 18), (x + w - 14, y + h - 26)], fill=(255, 255, 255),
           width=5)
    cx, cy, r = x + w // 2, y + h // 2 + 8, 46
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 255, 255),
              outline=INK, width=3)
    d.polygon([(cx - 12, cy - 8), (cx + 12, cy - 8), (cx + 18, cy + 10),
               (cx, cy + 22), (cx - 18, cy + 10)], fill=INK)
    for ang in (40, 140, 230, 320):
        import math
        a = math.radians(ang)
        d.line([(cx, cy), (cx + int(r * 0.9 * math.cos(a)),
                           cy + int(r * 0.9 * math.sin(a)))], fill=INK, width=2)


def scene_chess(d, x, y, w, h):
    """Small chess board with king and pawn, scaled to the box."""
    s = max(8, min(w, h) // 4)
    ox, oy = x + 4, y + 4
    for r in range(4):
        for c in range(4):
            fill = (255, 255, 255) if (r + c) % 2 == 0 else INK
            d.rectangle([ox + c * s, oy + r * s, ox + (c + 1) * s,
                         oy + (r + 1) * s], fill=fill, outline=INK, width=1)
    if s >= 20:
        # king on a light square
        kx, ky = ox + 3 * s + s // 2, oy + s // 2
        d.ellipse([kx - 9, ky - 6, kx + 9, ky + 12], fill=RED, outline=INK, width=2)
        d.rectangle([kx - 2, ky - 14, kx + 2, ky - 4], fill=RED, outline=INK, width=1)
        # pawn on a dark square
        px, py = ox + 1 * s + s // 2, oy + 2 * s + s // 2
        d.ellipse([px - 8, py - 2, px + 8, py + 10], fill=(255, 255, 255),
                  outline=INK, width=2)
        d.ellipse([px - 5, py - 12, px + 5, py - 2], fill=(255, 255, 255),
                  outline=INK, width=2)


# ---------------------------------------------------------------- page
def render():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 28  # margin

    # masthead
    d.line([(M, 28), (W - M, 28)], fill=RULE, width=3)
    d.text((M, 36), "THE SUNDAY GLOBE", font=font(SERIF_B, 60), fill=INK)
    y = 112
    d.line([(M, y), (W - M, y)], fill=RULE, width=2)
    y += 10
    d.text((M, y), "SUNDAY, 6 DECEMBER 2026  •  WORLD NEWS IN ONE PAGE",
           font=font(SANS_B, 20), fill=NAVY)
    d.text((W - M - 92, y), "No. 340", font=font(SANS, 18), fill=GREY)
    y += 28
    d.line([(M, y), (W - M, y)], fill=RULE, width=3)

    # ---- lead story: Northern Cyprus votes
    ly = 160
    d.rectangle([M, ly, W - M, 452], fill=CARD, outline=RULE, width=2)
    tx = M + 22
    y = kicker(d, tx, ly + 14, "ELECTION DAY  •  NORTHERN CYPRUS")
    y = para(d, (tx, y), "Northern Cyprus votes\nin snap parliament poll",
             font(SERIF_B, 40), 590, leading=46)
    y += 4
    y = para(d, (tx, y),
             "Voters across six districts elect all 50 seats of the Assembly of "
             "the Republic today, 08:00–18:00, in the first vote since mixed "
             "voting was abolished. Polls put the centre-left CTP close to the "
             "26 seats needed to govern alone; local councils are elected the "
             "same day.",
             font(SERIF, 19), 590, leading=25)
    y += 6
    source_line(d, tx, y, "Sources: Reuters diary; The Levant Files; Wikipedia — 6 Dec 2026")
    scene_ballot(d, W - M - 330, ly + 30, 300, 250)

    # ---- row of two cards
    def card(x, y, w, h, kick, head, body, src, scene):
        d.rectangle([x, y, x + w, y + h], fill=CARD, outline=RULE, width=2)
        cx = x + 18
        tw = w - 168  # text column; scene takes the right 132 px
        cy = kicker(d, cx, y + 12, kick)
        cy = para(d, (cx, cy), head, font(SERIF_B, 27), tw, leading=31)
        cy += 2
        para(d, (cx, cy), body, font(SERIF, 16), tw, leading=20)
        scene(d, x + w - 148, y + 16, 132, 116)
        source_line(d, cx, y + h - 26, src)

    row2_y, row2_h = 466, 230
    cw = (W - 2 * M - 16) // 2
    card(M, row2_y, cw, row2_h,
         "AFRICA  •  RESULTS DUE",
         "Gambia awaits its verdict",
         "Gambians voted on Saturday by dropping marbles into drums; "
         "1.15m were registered. The result is announced tonight. "
         "Barrow seeks a third term.",
         "Sources: Reuters; Al Jazeera — 6 Dec 2026",
         scene_marbles)
    card(M + cw + 16, row2_y, cw, row2_h,
         "DIPLOMACY  •  HANOI",
         "Babiš begins Vietnam visit",
         "Czech PM Babiš starts a four-day visit today to deepen a "
         "strategic partnership; a Hanoi hi-tech park and a Škoda plant "
         "are first on the tour.",
         "Source: Vietnam Government Portal — 6 Dec 2026",
         scene_hanoi)

    row3_y, row3_h = 710, 230
    card(M, row3_y, cw, row3_h,
         "SPORT  •  ABU DHABI",
         "Finale day at Yas Marina",
         "The F1 season ends today. Red Bull's Isack Hadjar starts "
         "from his maiden pole — 1:23.956 on Saturday — ahead of champion "
         "Antonelli; Verstappen fourth.",
         "Sources: FIA; Reuters — 6 Dec 2026",
         scene_racecar)
    card(M + cw + 16, row3_y, cw, row3_h,
         "FOOTBALL  •  ENGLAND",
         "Derby Sunday in the Premier League",
         "Spurs host leaders Arsenal at 16:30 in the North London derby. "
         "Earlier: Newcastle v Sunderland and Everton v Fulham, both 14:00.",
         "Sources: Premier League; TNT Sports — 6 Dec 2026",
         scene_football)

    # ---- bottom strip: chess + footer
    by = 950
    d.rectangle([M, by, W - M, 1002], fill=CARD, outline=RULE, width=2)
    scene_chess(d, M + 10, by + 3, 46, 46)
    para(d, (M + 66, by + 7),
         "CHESS — GENEVA:  Game 10 of the world title match is played today. "
         "Challenger Javokhir Sindarov leads defending champion D. Gukesh.  "
         "Source: Chess.com — 6 Dec 2026",
         font(SERIF, 16), 880, leading=20)
    d.text((M, 1008), "Every story on this page is dated Sunday 6 December 2026 (UTC).",
           font=font(SANS, 13), fill=GREY)
    return img


def main():
    img = render()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    img.save(dst, format="PNG", optimize=True)
    size = os.path.getsize(dst)
    assert img.size == (1024, 1024), img.size
    assert size <= 1_048_576, f"entry.png too big: {size} bytes"
    print(f"wrote {dst} 1024x1024 {size} bytes")


if __name__ == "__main__":
    main()
