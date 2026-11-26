"""Render the 25 November 2026 world-news front page as one 1024x1024 PNG.

Deterministic: no randomness, no network, fixed fonts and colours.
Run: python build_image.py
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W = H = 1024

NAVY = "#0E1726"
NAVY_2 = "#101C2E"
NAVY_3 = "#16243A"
PAPER = "#F7F4EC"
WHITE = "#FFFFFF"
INK = "#11203A"
BODY = "#37455B"
MUTED = "#6B7787"
RED = "#D9463B"
TEAL = "#2BB3A3"
GOLD = "#E9B44C"
VIOLET = "#7A5CC6"
PALE = "#D7E1EC"
FAINT = "#7E93A9"

FONT_DIR = Path("C:/Windows/Fonts")


def font(size, bold=False, serif=False):
    if serif:
        name = "georgiab.ttf" if bold else "georgia.ttf"
    else:
        name = "arialbd.ttf" if bold else "arial.ttf"
    path = FONT_DIR / name
    if not path.exists():
        path = FONT_DIR / ("arialbd.ttf" if bold else "arial.ttf")
    return ImageFont.truetype(str(path), size)


def wrap(draw, text, fnt, max_width):
    words = text.split()
    lines, line = [], ""
    for word in words:
        trial = f"{line} {word}".strip()
        if draw.textbbox((0, 0), trial, font=fnt)[2] <= max_width or not line:
            line = trial
        else:
            lines.append(line)
            line = word
    if line:
        lines.append(line)
    return lines


def para(draw, xy, text, fnt, fill, max_width, leading=1.22):
    x, y = xy
    for line in wrap(draw, text, fnt, max_width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += int(fnt.size * leading)
    return y


def card(draw, box, accent, top=4):
    draw.rounded_rectangle(box, radius=14, fill=WHITE)
    x0, y0, x1, y1 = box
    draw.rounded_rectangle((x0, y0, x1, y0 + top), radius=2, fill=accent)
    draw.rectangle((x0, y0 + top - 2, x1, y0 + top), fill=accent)


def main():
    img = Image.new("RGB", (W, H), NAVY)
    d = ImageDraw.Draw(img)

    # Masthead --------------------------------------------------------------
    d.rectangle((0, 0, W, 118), fill=NAVY_2)
    d.rectangle((0, 116, W, 119), fill=GOLD)
    d.text((38, 22), "THE WEDNESDAY WIRE", font=font(47, bold=True, serif=True), fill=WHITE)
    d.text((986, 34), "WORLD EDITION  ·  25 NOV 2026", font=font(19, bold=True), fill="#9FB3C8", anchor="ra")
    d.text((40, 84), "ONE DAY  ·  ONE IMAGE  ·  THE STORIES THAT MOVED WEDNESDAY", font=font(17), fill=GOLD)

    # Lead ------------------------------------------------------------------
    lead = (28, 132, 996, 384)
    d.rounded_rectangle(lead, radius=14, fill=PAPER)
    d.rounded_rectangle((28, 132, 42, 384), radius=3, fill=RED)
    d.rectangle((36, 132, 42, 384), fill=RED)
    d.text((60, 148), "01  /  TRADE  ·  WASHINGTON", font=font(16, bold=True), fill=RED)
    d.text((60, 174), "US PROPOSES TARIFFS", font=font(41, bold=True, serif=True), fill=INK)
    d.text((60, 223), "ON 14 ECONOMIES", font=font(41, bold=True, serif=True), fill=INK)
    d.text((60, 281), "Overcapacity duties: China 20%  ·  Vietnam 35%  ·  India 25%  ·  EU 15%", font=font(19), fill=BODY)
    d.text((60, 311), "Proposals only — hearings first, possible January start.", font=font(16), fill=MUTED)

    d.text((722, 156), "PROPOSED RATE", font=font(14, bold=True), fill=MUTED)
    rates = [("VIETNAM", 35, RED), ("INDIA", 25, RED), ("CHINA", 20, GOLD),
             ("MALAYSIA", 19, TEAL), ("EU / JAPAN", 15, TEAL)]
    for i, (label, value, colour) in enumerate(rates):
        y = 184 + i * 37
        d.text((722, y), label, font=font(14, bold=True), fill=BODY)
        bar_w = int(value / 35 * 168)
        d.rounded_rectangle((822, y + 1, 990, y + 17), radius=5, fill="#E4E0D6")
        d.rounded_rectangle((822, y + 1, 822 + bar_w, y + 17), radius=5, fill=colour)
        d.text((996, y - 1), f"{value}%", font=font(14, bold=True), fill=INK, anchor="ra")

    # Row two ---------------------------------------------------------------
    left = (28, 396, 500, 612)
    card(d, left, TEAL)
    d.text((48, 412), "02  /  MARKETS  ·  SEOUL — TAIPEI", font=font(15, bold=True), fill=TEAL)
    para(d, (48, 438), "AI doubts send Asian chip stocks tumbling", font(26, bold=True, serif=True), INK, 428, 1.16)
    d.line([(48, 556), (110, 548), (172, 566), (234, 552), (296, 580), (358, 572), (420, 596), (484, 590)], fill=RED, width=4, joint="curve")
    d.text((48, 574), "Kospi −6.2%   Samsung −9.9%   SK Hynix −11.3%", font=font(16, bold=True), fill=BODY)

    right = (520, 396, 996, 612)
    card(d, right, VIOLET)
    d.text((540, 412), "03  /  SPACE  ·  JIUQUAN", font=font(15, bold=True), fill=VIOLET)
    para(d, (540, 438), "Shenzhou-24 takes first foreign guest to Tiangong", font(25, bold=True, serif=True), INK, 400, 1.16)
    # Small orbital mark
    d.ellipse((886, 500, 958, 572), outline=VIOLET, width=3)
    d.ellipse((912, 526, 932, 546), fill=VIOLET)
    d.ellipse((890, 520, 900, 530), fill=GOLD)
    d.ellipse((946, 552, 956, 562), fill=GOLD)
    d.text((540, 574), "Pakistan's Zeeshan Ali docks in 3½ hours.", font=font(16, bold=True), fill=BODY)

    # Row three -------------------------------------------------------------
    tier3 = [
        (28, RED, "04  /  WAR  ·  SAMARA", "Ukrainian drones hit two Volga refineries", "Fires at Syzran and Kuibyshev plants."),
        (348, GOLD, "05  /  ENERGY  ·  LONDON", "UK bills to jump 26% on war gas shock", "About £443 more a year for 20m homes."),
        (668, TEAL, "06  /  LABOUR  ·  DHAKA", "Garment workers win a 36% pay rise", "Minimum wage 12,500 → 17,000 taka."),
    ]
    for x, accent, kicker, head, foot in tier3:
        width = 312 if x < 668 else 328
        card(d, (x, 624, x + width, 814), accent)
        d.text((x + 18, 640), kicker, font=font(14, bold=True), fill=accent)
        para(d, (x + 18, 666), head, font(22, bold=True, serif=True), INK, width - 36, 1.16)
        para(d, (x + 18, 770), foot, font(15), MUTED, width - 36, 1.15)

    # Also-strip -------------------------------------------------------------
    d.rounded_rectangle((28, 826, 996, 1002), radius=14, fill=NAVY_3)
    d.text((48, 842), "ALSO ON WEDNESDAY", font=font(19, bold=True), fill=GOLD)
    briefs_left = [
        "UN: five women killed each hour by kin",
        "Solomon Islands picks Australia as partner",
        "Coalition strikes Hodeidah after Riyadh drone",
        "Indonesia mine flood: 3 dead, 23 trapped",
    ]
    briefs_right = [
        "Iran: mines set two Hormuz tankers ablaze",
        "Gaza strike kills Hamas security chief",
        "London Tube strike halts two lines",
        "Japan exports +3.2% as chip demand returns",
    ]
    for i, line in enumerate(briefs_left):
        d.text((48, 878 + i * 26), "·  " + line, font=font(16), fill=PALE)
    for i, line in enumerate(briefs_right):
        d.text((522, 878 + i * 26), "·  " + line, font=font(16), fill=PALE)
    d.text((48, 984), "Sources: Reuters · CNBC · Al Jazeera · AFP · UNODC · Xinhua", font=font(12), fill=FAINT)

    out = Path(__file__).with_name("entry.png")
    img.save(out, format="PNG", optimize=False)
    print(f"wrote {out} ({out.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
