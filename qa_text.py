"""Static text-fit checks: every string must fit its card at render size."""

from PIL import Image, ImageDraw

from build_image import BODY, INK, MUTED, PALE, font, wrap

d = ImageDraw.Draw(Image.new("RGB", (1024, 1024)))


def width(text, fnt):
    return d.textbbox((0, 0), text, font=fnt)[2]


def check(name, text, fnt, limit):
    w = width(text, fnt)
    status = "OK" if w <= limit else "OVERFLOW"
    print(f"{status:8} {name:24} {w:4d} / {limit:4d}")
    assert w <= limit, name


check("masthead", "THE WEDNESDAY WIRE", font(47, bold=True, serif=True), 700)
check("date right", "WORLD EDITION  ·  25 NOV 2026", font(19, bold=True), 500)
check("lead subhead", "Overcapacity duties: China 20%  ·  Vietnam 35%  ·  India 25%  ·  EU 15%", font(19), 645)
check("lead note", "Proposals only — hearings first, possible January start.", font(16), 645)

head2 = "AI doubts send Asian chip stocks tumbling"
lines = wrap(d, head2, font(26, bold=True, serif=True), 428)
print("row2 left headline lines:", len(lines))
assert len(lines) <= 2
for line in lines:
    check("row2 headline", line, font(26, bold=True, serif=True), 428)
check("row2 left footer", "Kospi −6.2%   Samsung −9.9%   SK Hynix −11.3%", font(16, bold=True), 428)

head3 = "Shenzhou-24 takes first foreign guest to Tiangong"
lines = wrap(d, head3, font(25, bold=True, serif=True), 350)
print("row2 right headline lines:", len(lines))
assert len(lines) <= 2
for line in lines:
    check("row2 headline", line, font(25, bold=True, serif=True), 350)
check("row2 right footer", "Pakistan's Zeeshan Ali docks in 3½ hours.", font(16, bold=True), 330)

for head, avail in [
    ("Ukrainian drones hit two Volga refineries", 276),
    ("UK bills to jump 26% on war gas shock", 276),
    ("Garment workers win a 36% pay rise", 292),
]:
    lines = wrap(d, head, font(22, bold=True, serif=True), avail)
    print("tier3 headline lines:", len(lines), head[:24])
    assert len(lines) <= 2
    for line in lines:
        check("tier3 headline", line, font(22, bold=True, serif=True), avail)

for foot, avail in [
    ("Fires at Syzran and Kuibyshev plants.", 276),
    ("About £443 more a year for 20m homes.", 276),
    ("Minimum wage 12,500 → 17,000 taka.", 292),
]:
    check("tier3 footer", foot, font(15), avail)

for line in [
    "·  UN: five women killed each hour by kin",
    "·  Solomon Islands picks Australia as partner",
    "·  Coalition strikes Hodeidah after Riyadh drone",
    "·  Indonesia mine flood: 3 dead, 23 trapped",
]:
    check("brief left", line, font(16), 460)
for line in [
    "·  Iran: mines set two Hormuz tankers ablaze",
    "·  Gaza strike kills Hamas security chief",
    "·  London Tube strike halts two lines",
    "·  Japan exports +3.2% as chip demand returns",
]:
    check("brief right", line, font(16), 450)
check("sources", "Sources: Reuters · CNBC · Al Jazeera · AFP · UNODC · Xinhua", font(12), 940)
print("ALL TEXT FITS")
