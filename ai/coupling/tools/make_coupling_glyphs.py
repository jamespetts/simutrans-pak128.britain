"""Generate the coupling-constraint glyph sheet and Obj=menu definitions.

Outputs New/gui/gui64/coupling_constraints.png (17 glyph cells in a 6 x 3 grid of
64-pixel cells, each glyph 16 x 16 pixels at the cell's top-left) and
New/gui/gui64/coupling_constraint_glyphs.dat. The glyph menu object names match the
values of the coupling_constraint_<n>_glyph translation keys in New/text/en.tab.
"""
import os
import sys

from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
GUI = os.path.join(ROOT, "New", "gui", "gui64")

BLACK = (28, 30, 36, 255)
STEEL = (112, 122, 134, 255)
LIGHT = (206, 212, 220, 255)
WHITE = (246, 246, 246, 255)
GOLD = (214, 164, 52, 255)
BLUE = (42, 98, 180, 255)
LBLUE = (142, 184, 232, 255)
DBLUE = (28, 62, 124, 255)
RED = (202, 62, 56, 255)
GREEN = (40, 132, 74, 255)
LGREEN = (122, 192, 132, 255)
PURPLE = (118, 76, 168, 255)
ORANGE = (224, 128, 40, 255)
YELLOW = (240, 198, 48, 255)
CYAN = (82, 182, 202, 255)

GLYPHS = [
    ("Drawhook", "Loose-link coupling"),
    ("Knuckle", "Knuckle coupler"),
    ("BSI", "BSI Compact coupler"),
    ("Tightlock", "Tightlock coupler"),
    ("Dellner", "Dellner coupler"),
    ("Scharfenberg", "Scharfenberg coupler"),
    ("Underground", "Underground and early electric automatic coupler"),
    ("SemiPermanent", "Semi-permanent coupler"),
    ("OffGauge", "Narrow-gauge, tram or maglev coupler"),
    ("Vacuum", "Automatic vacuum brake pipe"),
    ("SimpleVacuum", "Simple vacuum brake pipe"),
    ("Air", "Automatic air brake pipe"),
    ("EP", "Electro-pneumatic brake control wires"),
    ("Chain", "Chain brake"),
    ("SteamHeat", "Steam-heating pipe"),
    ("ElectricSupply", "Electric train supply"),
    ("CoachingStock", "Passenger coaching stock body"),
]


def canvas():
    return Image.new("RGBA", (16, 16), (0, 0, 0, 0))


def draw_drawhook():
    im = canvas(); d = ImageDraw.Draw(im)
    # side buffers
    d.rectangle([0, 4, 2, 9], fill=STEEL, outline=BLACK)
    d.rectangle([13, 4, 15, 9], fill=STEEL, outline=BLACK)
    d.line([(2, 6), (4, 6)], fill=BLACK)
    d.line([(11, 6), (13, 6)], fill=BLACK)
    # central drawhook and shank
    d.rectangle([7, 0, 8, 8], fill=BLACK)
    d.line([(8, 8), (10, 10), (10, 12), (8, 14), (4, 13)], fill=BLACK, width=2)
    # link loop over the hook
    d.ellipse([3, 8, 8, 14], outline=GOLD, width=2)
    return im


def draw_knuckle():
    im = canvas(); d = ImageDraw.Draw(im)
    d.polygon([(0, 2), (6, 2), (9, 8), (6, 14), (0, 14)], fill=BLUE, outline=BLACK)
    d.polygon([(15, 2), (10, 2), (8, 8), (10, 14), (15, 14)], fill=DBLUE, outline=BLACK)
    d.line([(7, 2), (7, 14)], fill=BLACK, width=1)
    d.ellipse([6, 6, 9, 9], fill=GOLD, outline=BLACK)
    return im


def draw_bsi():
    im = canvas(); d = ImageDraw.Draw(im)
    d.rectangle([0, 6, 2, 9], fill=GOLD, outline=BLACK)
    d.rectangle([13, 6, 15, 9], fill=GOLD, outline=BLACK)
    d.ellipse([1, 1, 14, 14], fill=BLUE, outline=BLACK)
    d.ellipse([3, 3, 12, 12], fill=LIGHT, outline=BLACK)
    d.ellipse([5, 4, 9, 9], fill=BLACK)
    d.ellipse([6, 10, 9, 13], fill=DBLUE)
    d.point([(4, 5), (11, 5), (4, 10), (11, 10)], fill=RED)
    return im


def draw_tightlock():
    im = canvas(); d = ImageDraw.Draw(im)
    d.polygon([(4, 0), (11, 0), (15, 4), (15, 11), (11, 15), (4, 15), (0, 11), (0, 4)], fill=STEEL, outline=BLACK)
    d.polygon([(5, 4), (10, 4), (11, 5), (11, 10), (10, 11), (5, 11), (4, 10), (4, 5)], fill=LIGHT, outline=BLACK)
    d.ellipse([6, 6, 9, 9], fill=RED, outline=BLACK)
    d.rectangle([6, 0, 9, 1], fill=BLACK)
    d.rectangle([6, 14, 9, 15], fill=BLACK)
    return im


def draw_dellner():
    im = canvas(); d = ImageDraw.Draw(im)
    d.rounded_rectangle([1, 3, 14, 12], radius=4, fill=BLUE, outline=BLACK)
    d.polygon([(4, 5), (8, 8), (4, 11)], fill=GOLD, outline=BLACK)
    d.polygon([(11, 5), (7, 8), (11, 11)], fill=ORANGE, outline=BLACK)
    d.line([(7, 7), (8, 7), (8, 8), (7, 8)], fill=LIGHT)
    return im


def draw_scharfenberg():
    im = canvas(); d = ImageDraw.Draw(im)
    d.rectangle([0, 6, 2, 9], fill=STEEL, outline=BLACK)
    d.rectangle([13, 6, 15, 9], fill=STEEL, outline=BLACK)
    d.ellipse([2, 2, 13, 13], fill=RED, outline=BLACK)
    d.rectangle([4, 7, 11, 8], fill=LIGHT)
    d.rectangle([7, 4, 8, 11], fill=LIGHT)
    d.ellipse([6, 6, 9, 9], fill=GOLD, outline=BLACK)
    return im


def draw_underground():
    im = canvas(); d = ImageDraw.Draw(im)
    d.arc([0, 3, 8, 12], 90, 270, fill=STEEL, width=2)
    d.arc([7, 3, 15, 12], 270, 90, fill=STEEL, width=2)
    d.ellipse([4, 4, 11, 11], fill=BLUE, outline=BLACK)
    d.ellipse([6, 6, 9, 9], fill=GOLD, outline=BLACK)
    d.line([(2, 4), (2, 8)], fill=GOLD, width=2)
    d.line([(13, 7), (13, 11)], fill=GOLD, width=2)
    return im


def draw_semi():
    im = canvas(); d = ImageDraw.Draw(im)
    d.rectangle([1, 1, 3, 14], fill=STEEL, outline=BLACK)
    d.rectangle([12, 1, 14, 14], fill=STEEL, outline=BLACK)
    d.line([(3, 5), (12, 10)], fill=BLACK, width=4)
    d.line([(3, 5), (12, 10)], fill=LIGHT, width=2)
    d.ellipse([2, 3, 5, 6], fill=GOLD, outline=BLACK)
    d.ellipse([10, 9, 13, 12], fill=GOLD, outline=BLACK)
    return im


def draw_offgauge():
    im = canvas(); d = ImageDraw.Draw(im)
    for x in (4, 9):
        d.rectangle([x, 1, x + 1, 14], fill=PURPLE, outline=BLACK)
    for y in (3, 7, 11):
        d.rectangle([2, y, 12, y + 1], fill=LIGHT, outline=BLACK)
    d.ellipse([6, 6, 9, 9], fill=GOLD, outline=BLACK)
    return im


def draw_vacuum():
    im = canvas(); d = ImageDraw.Draw(im)
    d.line([(0, 12), (5, 11), (8, 9)], fill=BLACK, width=4)
    d.line([(0, 12), (5, 11), (8, 9)], fill=GREEN, width=2)
    d.ellipse([6, 3, 15, 11], fill=GREEN, outline=BLACK)
    d.ellipse([8, 5, 12, 9], fill=LGREEN, outline=BLACK)
    d.line([(2, 7), (4, 10)], fill=STEEL, width=1)
    return im


def draw_simple_vacuum():
    im = canvas(); d = ImageDraw.Draw(im)
    d.line([(15, 12), (10, 11), (8, 10)], fill=BLACK, width=4)
    d.line([(15, 12), (10, 11), (8, 10)], fill=GREEN, width=2)
    # open cup (hollow) instead of the automatic vacuum's filled disc
    d.arc([1, 3, 10, 12], 40, 320, fill=BLACK, width=4)
    d.arc([1, 3, 10, 12], 40, 320, fill=LGREEN, width=2)
    d.line([(4, 5), (3, 7)], fill=GREEN, width=2)
    return im


def draw_air():
    im = canvas(); d = ImageDraw.Draw(im)
    # pressure gauge
    d.ellipse([4, 0, 11, 7], fill=WHITE, outline=BLUE)
    d.line([(7, 4), (9, 2)], fill=BLACK, width=1)
    d.point([(7, 4)], fill=BLACK)
    # twin hose couplings below
    d.arc([0, 5, 15, 15], 20, 160, fill=BLUE, width=2)
    d.ellipse([0, 10, 4, 14], fill=LBLUE, outline=BLACK)
    d.ellipse([11, 10, 15, 14], fill=LBLUE, outline=BLACK)
    return im


def draw_ep():
    im = canvas(); d = ImageDraw.Draw(im)
    pts = [(0, 11), (2, 11), (2, 8), (5, 8), (5, 11), (7, 11),
           (7, 6), (10, 6), (10, 11), (12, 11), (12, 8), (15, 8)]
    d.line(pts, fill=BLACK, width=3, joint="curve")
    d.line(pts, fill=YELLOW, width=1, joint="curve")
    d.ellipse([0, 12, 2, 14], fill=BLUE, outline=BLACK)
    d.ellipse([13, 12, 15, 14], fill=BLUE, outline=BLACK)
    return im


def draw_chain():
    im = canvas(); d = ImageDraw.Draw(im)
    d.ellipse([0, 8, 7, 15], outline=STEEL, width=2)
    d.ellipse([4, 4, 11, 11], outline=BLACK, width=3)
    d.ellipse([4, 4, 11, 11], outline=STEEL, width=2)
    d.ellipse([8, 0, 15, 7], outline=STEEL, width=2)
    d.point([(2, 10), (6, 6), (10, 2)], fill=LIGHT)
    return im


def draw_steam_heat():
    im = canvas(); d = ImageDraw.Draw(im)
    # copper steam pipe with valve
    d.rectangle([0, 11, 9, 13], fill=ORANGE, outline=BLACK)
    d.rectangle([9, 9, 11, 14], fill=GOLD, outline=BLACK)
    # steam puffs
    for x, y in ((7, 0), (3, 2), (10, 3)):
        d.ellipse([x, y, x + 5, y + 5], fill=LIGHT, outline=STEEL)
    return im


def draw_electric_supply():
    im = canvas(); d = ImageDraw.Draw(im)
    # heater element
    d.rectangle([8, 2, 15, 14], fill=LIGHT, outline=BLACK)
    for x in (9, 11, 13):
        d.line([(x, 4), (x, 12)], fill=RED, width=1)
    # lightning bolt
    d.polygon([(5, 0), (1, 8), (4, 8), (2, 15), (8, 6), (5, 6)], fill=YELLOW, outline=BLACK)
    return im


def draw_coaching_stock():
    im = canvas(); d = ImageDraw.Draw(im)
    # passenger carriage body with windows and bogies
    d.rectangle([0, 2, 15, 10], fill=LIGHT, outline=BLACK)
    d.line([(0, 3), (15, 3)], fill=RED, width=1)
    for x in (1, 5, 9, 12):
        d.rectangle([x, 5, x + 2, 8], fill=DBLUE, outline=BLACK)
    d.rectangle([0, 10, 15, 11], fill=STEEL, outline=BLACK)
    for x in (3, 10):
        d.ellipse([x, 11, x + 3, 14], fill=BLACK, outline=STEEL)
        d.point([(x + 1, 12)], fill=GOLD)
    return im


DRAWERS = [
    draw_drawhook, draw_knuckle, draw_bsi, draw_tightlock, draw_dellner,
    draw_scharfenberg, draw_underground, draw_semi, draw_offgauge, draw_vacuum,
    draw_simple_vacuum, draw_air, draw_ep, draw_chain, draw_steam_heat,
    draw_electric_supply, draw_coaching_stock,
]


def main():
    sheet = Image.new("RGBA", (6 * 64, 3 * 64), (0, 0, 0, 0))
    for i, fn in enumerate(DRAWERS):
        icon = fn()
        row, col = divmod(i, 6)
        sheet.alpha_composite(icon, (col * 64, row * 64))
    png_path = os.path.join(GUI, "coupling_constraints.png")
    sheet.save(png_path)
    lines = [
        "# Coupling-constraint glyphs, generated by New/ai/coupling/tools/make_coupling_glyphs.py",
        "# One Obj=menu image per category 0-16; values match coupling_constraint_<n>_glyph in text/en.tab.",
        "",
    ]
    for i, (key, label) in enumerate(GLYPHS):
        row, col = divmod(i, 6)
        lines += [
            "Obj=menu",
            "name=CouplingConstraint%s" % key,
            "copyright=James E. Petts",
            "# %d %s" % (i, label),
            "Image[0]=> coupling_constraints.%d.%d" % (row, col),
            "--------------------",
            "",
        ]
    dat_path = os.path.join(GUI, "coupling_constraint_glyphs.dat")
    with open(dat_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(lines))
    print("wrote", png_path, "and", dat_path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
