"""Build a slide deck for the iGCSE Geography lesson on 6, 8 and 12 mark questions."""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE

NAVY = RGBColor(0x0F, 0x2E, 0x5C)
TEAL = RGBColor(0x1F, 0x8E, 0x9D)
ORANGE = RGBColor(0xE8, 0x7A, 0x1E)
LIGHT = RGBColor(0xF4, 0xF6, 0xF8)
DARK = RGBColor(0x22, 0x2A, 0x35)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
GREEN = RGBColor(0x2E, 0x8B, 0x57)
RED = RGBColor(0xC0, 0x39, 0x2B)

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
SW, SH = prs.slide_width, prs.slide_height
BLANK = prs.slide_layouts[6]


def add_bg(slide, color=WHITE):
    bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, SW, SH)
    bg.line.fill.background()
    bg.fill.solid()
    bg.fill.fore_color.rgb = color
    return bg


def add_band(slide, top, height, color):
    band = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, top, SW, height)
    band.line.fill.background()
    band.fill.solid()
    band.fill.fore_color.rgb = color
    return band


def add_text(slide, left, top, width, height, text, *, size=18, bold=False,
             color=DARK, align=None, font="Calibri"):
    from pptx.enum.text import PP_ALIGN
    tb = slide.shapes.add_textbox(left, top, width, height)
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.05)
    tf.margin_right = Inches(0.05)
    lines = text.split("\n") if isinstance(text, str) else text
    for i, line in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        if align == "center":
            p.alignment = PP_ALIGN.CENTER
        elif align == "right":
            p.alignment = PP_ALIGN.RIGHT
        run = p.add_run()
        run.text = line
        run.font.name = font
        run.font.size = Pt(size)
        run.font.bold = bold
        run.font.color.rgb = color
    return tb


def add_bullets(slide, left, top, width, height, items, *, size=18, color=DARK,
                bullet="•", spacing=6):
    tb = slide.shapes.add_textbox(left, top, width, height)
    tf = tb.text_frame
    tf.word_wrap = True
    for i, item in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.space_after = Pt(spacing)
        run = p.add_run()
        run.text = f"{bullet}  {item}" if bullet else item
        run.font.name = "Calibri"
        run.font.size = Pt(size)
        run.font.color.rgb = color
    return tb


def title_slide(slide, eyebrow, title, subtitle):
    add_bg(slide, NAVY)
    add_band(slide, Inches(0), Inches(0.45), ORANGE)
    add_band(slide, SH - Inches(0.45), Inches(0.45), TEAL)
    add_text(slide, Inches(0.8), Inches(1.4), Inches(11.5), Inches(0.6),
             eyebrow, size=20, bold=True, color=ORANGE)
    add_text(slide, Inches(0.8), Inches(2.0), Inches(11.5), Inches(2.4),
             title, size=54, bold=True, color=WHITE)
    add_text(slide, Inches(0.8), Inches(5.2), Inches(11.5), Inches(0.8),
             subtitle, size=22, color=WHITE)


def header(slide, eyebrow, title):
    add_bg(slide, WHITE)
    add_band(slide, 0, Inches(1.4), NAVY)
    add_band(slide, Inches(1.4), Inches(0.08), ORANGE)
    add_text(slide, Inches(0.7), Inches(0.25), Inches(12), Inches(0.5),
             eyebrow, size=14, bold=True, color=ORANGE)
    add_text(slide, Inches(0.7), Inches(0.55), Inches(12), Inches(0.9),
             title, size=34, bold=True, color=WHITE)


def footer(slide, page, total):
    add_text(slide, Inches(0.5), SH - Inches(0.4), Inches(6), Inches(0.3),
             "NetSchool Revision Guide  |  iGCSE Geography (Edexcel 4GE1)",
             size=10, color=NAVY)
    add_text(slide, SW - Inches(2), SH - Inches(0.4), Inches(1.5), Inches(0.3),
             f"{page} / {total}", size=10, color=NAVY, align="right")


def card(slide, left, top, width, height, fill=LIGHT, border=None):
    shp = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
    shp.adjustments[0] = 0.06
    shp.fill.solid()
    shp.fill.fore_color.rgb = fill
    if border:
        shp.line.color.rgb = border
        shp.line.width = Pt(1.5)
    else:
        shp.line.fill.background()
    shp.shadow.inherit = False
    return shp


# ---------- SLIDES ----------
slides_total = 18  # placeholder, set below after building

# Slide 1 — Title
s = prs.slides.add_slide(BLANK)
title_slide(
    s,
    "iGCSE Geography (Edexcel 4GE1)  •  Paper 1 & Paper 2",
    "Smash the 6, 8 & 12 Mark Questions",
    "The structures top students use — copy them in the exam.",
)

# Slide 2 — Why these questions matter
s = prs.slides.add_slide(BLANK)
header(s, "READ THIS FIRST", "Why these questions decide your grade")
add_text(s, Inches(0.7), Inches(1.7), Inches(12), Inches(0.6),
         "Examiners say the same four things every year:",
         size=18, color=DARK)
items = [
    ("1", "They didn't answer the command word."),
    ("2", "They just described the resource — they didn't analyse it."),
    ("3", "They forgot to add their own knowledge."),
    ("4", "They didn't write a conclusion / judgement."),
]
y = Inches(2.5)
for num, txt in items:
    card(s, Inches(0.7), y, Inches(12), Inches(0.85), fill=LIGHT)
    badge = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(0.95), y + Inches(0.18), Inches(0.5), Inches(0.5))
    badge.fill.solid(); badge.fill.fore_color.rgb = ORANGE; badge.line.fill.background()
    add_text(s, Inches(0.95), y + Inches(0.20), Inches(0.5), Inches(0.5),
             num, size=16, bold=True, color=WHITE, align="center")
    add_text(s, Inches(1.6), y + Inches(0.22), Inches(10.8), Inches(0.5),
             txt, size=18, color=DARK)
    y += Inches(0.95)
add_text(s, Inches(0.7), Inches(6.5), Inches(12), Inches(0.5),
         "Fix these four things and your grade goes up. That's it.",
         size=18, bold=True, color=TEAL)

# Slide 3 — The 4 universal rules
s = prs.slides.add_slide(BLANK)
header(s, "THE FOUR RULES", "Apply these to every long-mark question")
rules = [
    ("Rule 1", "Underline the command word", "Different commands want different things — treat them all the same and you lose marks."),
    ("Rule 2", "Use the resource — don't copy it", "Quote a number / place / feature, then EXPLAIN what it means using your own knowledge."),
    ("Rule 3", "Blend two ingredients", "Your own knowledge (case studies, processes, theory) PLUS the resource. One alone = stuck in Level 2."),
    ("Rule 4", "Always write a judgement", "A final sentence linking back to the question can lift you into Level 3. For Assess / Evaluate / Discuss it's essential."),
]
positions = [(0.7, 1.7), (6.95, 1.7), (0.7, 4.55), (6.95, 4.55)]
for (lbl, ttl, body), (lx, ly) in zip(rules, positions):
    card(s, Inches(lx), Inches(ly), Inches(5.85), Inches(2.65), fill=LIGHT, border=NAVY)
    add_text(s, Inches(lx + 0.25), Inches(ly + 0.15), Inches(5.4), Inches(0.4),
             lbl.upper(), size=12, bold=True, color=ORANGE)
    add_text(s, Inches(lx + 0.25), Inches(ly + 0.5), Inches(5.4), Inches(0.6),
             ttl, size=20, bold=True, color=NAVY)
    add_text(s, Inches(lx + 0.25), Inches(ly + 1.2), Inches(5.4), Inches(1.4),
             body, size=15, color=DARK)

# Slide 4 — Command words table
s = prs.slides.add_slide(BLANK)
header(s, "RULE 1 — DEEP DIVE", "What each command word actually wants")
cmds = [
    ("Explain", "Give reasons. WHY does it happen?"),
    ("Suggest", "Give a sensible reason — you might not be 100% sure."),
    ("Analyse", "Break it down + show how things connect + judge."),
    ("Assess", "Which factor matters MOST? Decide."),
    ("Evaluate", "Strengths AND weaknesses + final verdict."),
    ("Discuss", "Argue both sides + take a position."),
]
y = Inches(1.75)
add_text(s, Inches(0.7), y, Inches(3.0), Inches(0.5), "Command", size=16, bold=True, color=WHITE)
add_text(s, Inches(3.9), y, Inches(8.7), Inches(0.5), "What it wants", size=16, bold=True, color=WHITE)
hdr = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.7), Inches(1.7), Inches(11.9), Inches(0.55))
hdr.fill.solid(); hdr.fill.fore_color.rgb = NAVY; hdr.line.fill.background()
hdr.shadow.inherit = False
# re-add text on top
add_text(s, Inches(0.9), Inches(1.78), Inches(3.0), Inches(0.5), "Command", size=16, bold=True, color=WHITE)
add_text(s, Inches(4.1), Inches(1.78), Inches(8.7), Inches(0.5), "What it wants", size=16, bold=True, color=WHITE)
y = Inches(2.35)
for i, (cmd, what) in enumerate(cmds):
    fill = LIGHT if i % 2 == 0 else WHITE
    row = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.7), y, Inches(11.9), Inches(0.65))
    row.fill.solid(); row.fill.fore_color.rgb = fill; row.line.color.rgb = RGBColor(0xDD, 0xDD, 0xDD)
    row.shadow.inherit = False
    add_text(s, Inches(0.9), y + Inches(0.13), Inches(3.0), Inches(0.5),
             cmd, size=16, bold=True, color=TEAL)
    add_text(s, Inches(4.1), y + Inches(0.15), Inches(8.5), Inches(0.5),
             what, size=14, color=DARK)
    y += Inches(0.65)

# Slide 5 — Rule 2: Quote + Explain
s = prs.slides.add_slide(BLANK)
header(s, "RULE 2 — DEEP DIVE", "Quote the resource, then explain it")
# Bad card
card(s, Inches(0.7), Inches(1.8), Inches(5.85), Inches(2.6), fill=LIGHT, border=RED)
add_text(s, Inches(0.95), Inches(1.95), Inches(5.4), Inches(0.4),
         "BAD ✗   (zero marks — just copying)", size=14, bold=True, color=RED)
add_text(s, Inches(0.95), Inches(2.45), Inches(5.4), Inches(1.9),
         '"Egypt has 4,400 sunshine hours."',
         size=18, color=DARK)
# Good card
card(s, Inches(6.8), Inches(1.8), Inches(5.85), Inches(2.6), fill=LIGHT, border=GREEN)
add_text(s, Inches(7.05), Inches(1.95), Inches(5.4), Inches(0.4),
         "GOOD ✓   (quote + explain = marks)", size=14, bold=True, color=GREEN)
add_text(s, Inches(7.05), Inches(2.45), Inches(5.4), Inches(1.9),
         '"Egypt has 4,400 sunshine hours per year, which means very high evaporation rates and reduced surface water — making water shortages worse."',
         size=15, color=DARK)
# Formula bar
card(s, Inches(0.7), Inches(4.7), Inches(11.95), Inches(2.0), fill=NAVY)
add_text(s, Inches(0.95), Inches(4.85), Inches(11.5), Inches(0.5),
         "THE FORMULA", size=14, bold=True, color=ORANGE)
add_text(s, Inches(0.95), Inches(5.25), Inches(11.5), Inches(1.5),
         "Specific quote (number, place, feature)  +  your own knowledge of WHY it matters  =  marks.",
         size=22, bold=True, color=WHITE)

# Slide 6 — Part 1 divider
s = prs.slides.add_slide(BLANK)
add_bg(s, TEAL)
add_band(s, Inches(0), Inches(0.45), ORANGE)
add_band(s, SH - Inches(0.45), Inches(0.45), NAVY)
add_text(s, Inches(0.8), Inches(2.2), Inches(11.5), Inches(0.6),
         "PART 1", size=22, bold=True, color=WHITE)
add_text(s, Inches(0.8), Inches(2.8), Inches(11.5), Inches(1.5),
         "The 6 Mark Question", size=60, bold=True, color=WHITE)
add_text(s, Inches(0.8), Inches(4.6), Inches(11.5), Inches(1.5),
         '"Explain TWO reasons why…"   →   Two Triples',
         size=24, color=WHITE)

# Slide 7 — 6 mark structure
s = prs.slides.add_slide(BLANK)
header(s, "6 MARKS — STRUCTURE", "Two Triples: 3 sentences per reason")
add_text(s, Inches(0.7), Inches(1.7), Inches(12), Inches(0.6),
         "6 marks = 3 marks per reason × 2 reasons. For EACH reason write 3 sentences:",
         size=16, color=DARK)
steps = [
    ("STEP 1", "Say it", "the geographical idea", ORANGE),
    ("STEP 2", "Explain it", "HOW it works", TEAL),
    ("STEP 3", "Link it", "back to the question", NAVY),
]
x = Inches(0.7)
for lbl, head, sub, col in steps:
    card(s, x, Inches(2.6), Inches(4.05), Inches(2.6), fill=col)
    add_text(s, x + Inches(0.3), Inches(2.8), Inches(3.7), Inches(0.4),
             lbl, size=14, bold=True, color=WHITE)
    add_text(s, x + Inches(0.3), Inches(3.3), Inches(3.7), Inches(0.7),
             head, size=28, bold=True, color=WHITE)
    add_text(s, x + Inches(0.3), Inches(4.2), Inches(3.7), Inches(0.8),
             sub, size=16, color=WHITE)
    x += Inches(4.2)
add_text(s, Inches(0.7), Inches(5.6), Inches(12), Inches(0.6),
         "Three sentences. Done. Move on.   ⏱  6–7 minutes total · ~150 words.",
         size=18, bold=True, color=NAVY)

# Slide 8 — 6 mark worked example
s = prs.slides.add_slide(BLANK)
header(s, "6 MARKS — WORKED EXAMPLE", '"Explain two ways tourism can have a negative impact on rural areas." (6)')
card(s, Inches(0.7), Inches(1.75), Inches(5.95), Inches(4.85), fill=LIGHT, border=TEAL)
add_text(s, Inches(0.95), Inches(1.9), Inches(5.5), Inches(0.4),
         "REASON 1 — Air pollution", size=14, bold=True, color=TEAL)
add_text(s, Inches(0.95), Inches(2.35), Inches(5.5), Inches(4.2),
         '"Tourists travel to rural areas in cars and coaches, increasing traffic. '
         'This raises emissions of CO₂ and nitrogen oxides in places that previously had clean air. '
         'This worsens air quality for residents and damages local ecosystems — a clear negative impact."',
         size=14, color=DARK)
card(s, Inches(6.7), Inches(1.75), Inches(5.95), Inches(4.85), fill=LIGHT, border=ORANGE)
add_text(s, Inches(6.95), Inches(1.9), Inches(5.5), Inches(0.4),
         "REASON 2 — Footpath erosion", size=14, bold=True, color=ORANGE)
add_text(s, Inches(6.95), Inches(2.35), Inches(5.5), Inches(4.2),
         '"Honeypot sites attract thousands of walkers along the same trails. '
         'Trampling compacts the soil, kills vegetation and exposes bare earth which then washes away in heavy rain. '
         'The landscape is permanently scarred — another negative environmental impact."',
         size=14, color=DARK)
add_text(s, Inches(0.7), Inches(6.75), Inches(12), Inches(0.4),
         "Two clearly DIFFERENT reasons · each ends by linking back to the question · specific words, not vague.",
         size=12, color=NAVY)

# Slide 9 — Part 2 divider
s = prs.slides.add_slide(BLANK)
add_bg(s, ORANGE)
add_band(s, Inches(0), Inches(0.45), NAVY)
add_band(s, SH - Inches(0.45), Inches(0.45), TEAL)
add_text(s, Inches(0.8), Inches(2.2), Inches(11.5), Inches(0.6),
         "PART 2", size=22, bold=True, color=WHITE)
add_text(s, Inches(0.8), Inches(2.8), Inches(11.5), Inches(1.5),
         "The 8 Mark Question", size=60, bold=True, color=WHITE)
add_text(s, Inches(0.8), Inches(4.6), Inches(11.5), Inches(1.5),
         "Resource + Analyse / Assess   →   PEEL × 3 + Judge",
         size=24, color=WHITE)

# Slide 10 — 8 mark mark split
s = prs.slides.add_slide(BLANK)
header(s, "8 MARKS — THE MARK SPLIT", "Half the marks come from the resource. Half from your head.")
card(s, Inches(0.7), Inches(1.85), Inches(5.95), Inches(3.0), fill=TEAL)
add_text(s, Inches(0.95), Inches(2.0), Inches(5.5), Inches(0.5),
         "4 MARKS  |  AO4", size=14, bold=True, color=WHITE)
add_text(s, Inches(0.95), Inches(2.55), Inches(5.5), Inches(1.0),
         "Use the RESOURCE well", size=26, bold=True, color=WHITE)
add_text(s, Inches(0.95), Inches(3.5), Inches(5.5), Inches(1.4),
         "Specific evidence — number, place, feature — used at least 3 times.",
         size=15, color=WHITE)
card(s, Inches(6.7), Inches(1.85), Inches(5.95), Inches(3.0), fill=NAVY)
add_text(s, Inches(6.95), Inches(2.0), Inches(5.5), Inches(0.5),
         "4 MARKS  |  AO2 / AO3", size=14, bold=True, color=ORANGE)
add_text(s, Inches(6.95), Inches(2.55), Inches(5.5), Inches(1.0),
         "OWN knowledge & understanding", size=24, bold=True, color=WHITE)
add_text(s, Inches(6.95), Inches(3.5), Inches(5.5), Inches(1.4),
         "Process / case study / theory the resource doesn't show.",
         size=15, color=WHITE)
card(s, Inches(0.7), Inches(5.1), Inches(11.95), Inches(1.6), fill=LIGHT, border=RED)
add_text(s, Inches(0.95), Inches(5.25), Inches(11.5), Inches(0.5),
         "⚠  WARNING", size=14, bold=True, color=RED)
add_text(s, Inches(0.95), Inches(5.65), Inches(11.5), Inches(0.9),
         "Do only one of those? Maximum Level 2.",
         size=22, bold=True, color=DARK)

# Slide 11 — PEEL structure
s = prs.slides.add_slide(BLANK)
header(s, "8 MARKS — STRUCTURE", "PEEL × 3 + Judgement")
add_text(s, Inches(0.7), Inches(1.65), Inches(12), Inches(0.5),
         'Open with: "There are three main reasons / factors / impacts…" Then for each point:',
         size=15, color=DARK)
peel = [
    ("P", "POINT", "the geographical reason in your own words", ORANGE),
    ("E", "EVIDENCE", "from the resource (specific number, place, feature)", TEAL),
    ("E", "EXPLAIN", "with your own knowledge — the WHY behind it", NAVY),
    ("L", "LINK", "back to the question", RGBColor(0x6A, 0x4C, 0x93)),
]
y = Inches(2.4)
for letter, label, body, col in peel:
    box = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.7), y, Inches(0.95), Inches(0.85))
    box.fill.solid(); box.fill.fore_color.rgb = col; box.line.fill.background()
    box.shadow.inherit = False
    add_text(s, Inches(0.7), y + Inches(0.1), Inches(0.95), Inches(0.7),
             letter, size=36, bold=True, color=WHITE, align="center")
    add_text(s, Inches(1.85), y + Inches(0.05), Inches(3.0), Inches(0.4),
             label, size=14, bold=True, color=col)
    add_text(s, Inches(1.85), y + Inches(0.4), Inches(10.5), Inches(0.5),
             body, size=16, color=DARK)
    y += Inches(0.95)
card(s, Inches(0.7), Inches(6.3), Inches(11.95), Inches(0.85), fill=ORANGE)
add_text(s, Inches(0.95), Inches(6.45), Inches(11.5), Inches(0.55),
         "FINISH WITH A JUDGEMENT — which factor matters most? what's the overall pattern?",
         size=16, bold=True, color=WHITE)

# Slide 12 — 8 mark worked example
s = prs.slides.add_slide(BLANK)
header(s, "8 MARKS — WORKED EXAMPLE",
       '"Analyse the reasons why some countries face severe water shortages." (8)')
add_text(s, Inches(0.7), Inches(1.65), Inches(12), Inches(0.5),
         'Opening: "Three factors explain severe water shortages: climate, population, and infrastructure."',
         size=14, bold=True, color=NAVY)
paras = [
    ("¶1 CLIMATE", TEAL,
     'P: Some countries are in arid zones with high evaporation.\n'
     'E: "Egypt has 4,400 sunshine hours per year."\n'
     'E: Intense radiation evaporates surface water; rainfall too low to recharge aquifers.\n'
     'L: So countries in this climate face permanent water deficit.'),
    ("¶2 POPULATION", ORANGE,
     'P: Rapid population growth puts huge demand on a fixed water supply.\n'
     "E: Country X's population doubled between 1990 and 2020.\n"
     'E: Per-capita supply drops below the 1,700 m³/year water-stress threshold.\n'
     'L: So even with rainfall, supply can\'t keep up — a human cause.'),
    ("¶3 INFRASTRUCTURE", NAVY,
     'P: Weak infrastructure means water is lost before it reaches users.\n'
     'E: Map shows worst-affected countries are lower-income.\n'
     'E: Up to 40% of treated water lost via leaks; no dams to store seasonal rain.\n'
     'L: This turns physical scarcity into economic scarcity.'),
]
x = Inches(0.7)
for ttl, col, body in paras:
    card(s, x, Inches(2.25), Inches(4.05), Inches(3.7), fill=LIGHT, border=col)
    add_text(s, x + Inches(0.2), Inches(2.35), Inches(3.7), Inches(0.4),
             ttl, size=12, bold=True, color=col)
    add_text(s, x + Inches(0.2), Inches(2.75), Inches(3.7), Inches(3.1),
             body, size=11, color=DARK)
    x += Inches(4.2)
card(s, Inches(0.7), Inches(6.1), Inches(11.95), Inches(1.05), fill=ORANGE)
add_text(s, Inches(0.95), Inches(6.2), Inches(11.5), Inches(0.4),
         "JUDGEMENT", size=12, bold=True, color=WHITE)
add_text(s, Inches(0.95), Inches(6.55), Inches(11.5), Inches(0.6),
         '"Climate is the underlying cause, but population pressure decides how severe the shortage feels — '
         'so the worst shortages happen where rapid growth meets an arid climate."',
         size=13, color=WHITE)

# Slide 13 — Levels
s = prs.slides.add_slide(BLANK)
header(s, "8 MARKS — MOVING UP THE LEVELS", "What separates Level 1 from Level 3")
levels = [
    ("LEVEL 1", "1–3 marks", "Described the resource. Listed unconnected ideas. No depth.", RED),
    ("LEVEL 2", "4–6 marks", "Explained some things. Used the resource a bit. Points are separate — they don't connect.", ORANGE),
    ("LEVEL 3", "7–8 marks", "Connected ideas. Used the resource AND own knowledge throughout. Finished with a clear judgement.", GREEN),
]
y = Inches(1.85)
for lbl, marks, desc, col in levels:
    card(s, Inches(0.7), y, Inches(11.95), Inches(1.55), fill=LIGHT, border=col)
    bar = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.7), y, Inches(0.25), Inches(1.55))
    bar.fill.solid(); bar.fill.fore_color.rgb = col; bar.line.fill.background(); bar.shadow.inherit = False
    add_text(s, Inches(1.1), y + Inches(0.15), Inches(3.0), Inches(0.5),
             lbl, size=20, bold=True, color=col)
    add_text(s, Inches(1.1), y + Inches(0.65), Inches(3.0), Inches(0.5),
             marks, size=14, bold=True, color=DARK)
    add_text(s, Inches(4.5), y + Inches(0.35), Inches(8.0), Inches(1.0),
             desc, size=15, color=DARK)
    y += Inches(1.7)

# Slide 14 — Part 3 divider
s = prs.slides.add_slide(BLANK)
add_bg(s, NAVY)
add_band(s, Inches(0), Inches(0.45), TEAL)
add_band(s, SH - Inches(0.45), Inches(0.45), ORANGE)
add_text(s, Inches(0.8), Inches(2.2), Inches(11.5), Inches(0.6),
         "PART 3", size=22, bold=True, color=ORANGE)
add_text(s, Inches(0.8), Inches(2.8), Inches(11.5), Inches(1.5),
         "The 12 Mark Question", size=60, bold=True, color=WHITE)
add_text(s, Inches(0.8), Inches(4.6), Inches(11.5), Inches(1.5),
         "Statement + Discuss / Evaluate + TWO resources   →   Mini essay",
         size=24, color=WHITE)
add_text(s, Inches(0.8), Inches(5.6), Inches(11.5), Inches(0.6),
         "Section C, Paper 2 (Q7)  ·  ⏱ 18–20 min  ·  ~400 words",
         size=18, color=ORANGE)

# Slide 15 — 12 mark structure + AOs
s = prs.slides.add_slide(BLANK)
header(s, "12 MARKS — IT'S A MINI ESSAY", "Marks split: 4 + 4 + 4")
ao = [
    ("4 MARKS  ·  AO2", "OWN KNOWLEDGE", "Theory, case studies, named examples.", TEAL),
    ("4 MARKS  ·  AO3", "APPLICATION", "Apply that knowledge to the issue & resources.", ORANGE),
    ("4 MARKS  ·  AO4", "RESOURCE USE", "Use BOTH resources skilfully — specific evidence.", NAVY),
]
x = Inches(0.7)
for lbl, head, body, col in ao:
    card(s, x, Inches(1.8), Inches(4.05), Inches(2.4), fill=col)
    add_text(s, x + Inches(0.3), Inches(1.95), Inches(3.7), Inches(0.4),
             lbl, size=12, bold=True, color=WHITE)
    add_text(s, x + Inches(0.3), Inches(2.4), Inches(3.7), Inches(0.6),
             head, size=22, bold=True, color=WHITE)
    add_text(s, x + Inches(0.3), Inches(3.1), Inches(3.7), Inches(1.1),
             body, size=14, color=WHITE)
    x += Inches(4.2)
card(s, Inches(0.7), Inches(4.5), Inches(11.95), Inches(2.6), fill=LIGHT, border=ORANGE)
add_text(s, Inches(0.95), Inches(4.65), Inches(11.5), Inches(0.5),
         "STRUCTURE — Intro + 2 FOR + 2 AGAINST + Judge", size=16, bold=True, color=ORANGE)
struct_lines = [
    "INTRO (1–2 sentences) — define key term, name the resources, hint at your position.",
    "FOR ¶1 — argument supporting it: evidence from RESOURCE 1 + own-knowledge case study + link.",
    "FOR ¶2 — another supporting point: evidence from RESOURCE 2 + a different piece of own knowledge.",
    "AGAINST ¶3 — counter-argument: evidence from either resource OR own knowledge + develop.",
    "AGAINST ¶4 — another counter point: new point, new evidence, new development.",
    "JUDGEMENT (2–4 sentences, DO NOT SKIP) — take a clear position, refer back to BOTH resources.",
]
add_bullets(s, Inches(0.95), Inches(5.05), Inches(11.5), Inches(2.0),
            struct_lines, size=12, color=DARK, bullet="▸", spacing=2)

# Slide 16 — 12 mark worked example
s = prs.slides.add_slide(BLANK)
header(s, "12 MARKS — WORKED EXAMPLE",
       '"The positive impacts of tourism outweigh the impacts on the environment. Discuss." (12)')
# Intro
card(s, Inches(0.7), Inches(1.65), Inches(11.95), Inches(0.85), fill=LIGHT, border=NAVY)
add_text(s, Inches(0.9), Inches(1.72), Inches(11.5), Inches(0.4),
         "INTRO", size=11, bold=True, color=NAVY)
add_text(s, Inches(0.9), Inches(2.0), Inches(11.5), Inches(0.5),
         "Tourism brings huge economic benefits but also major environmental costs. Use Fig 8a (drivers of tourism growth) and Fig 8b (transport CO₂) to discuss both sides.",
         size=11, color=DARK)
# 2 for / 2 against quadrants
quad = [
    ("FOR ¶1 — Economic multiplier", GREEN, Inches(0.7), Inches(2.65),
     "Fig 8a: tourist numbers rising fast (budget airlines, paid leave). Kenya: tourism ≈ 10% of GDP, 1.1m jobs (own knowledge) — funds schools, hospitals, infrastructure."),
    ("FOR ¶2 — Conservation funding", GREEN, Inches(6.7), Inches(2.65),
     "Maasai Mara park entry fees fund anti-poaching patrols (own knowledge). Tourism actively protects some fragile environments."),
    ("AGAINST ¶3 — Aviation emissions", RED, Inches(0.7), Inches(4.45),
     "Fig 8b: international aviation emissions rising sharply. Hard to decarbonise; long-haul flights (e.g. Maldives) have huge per-passenger CO₂ (own knowledge)."),
    ("AGAINST ¶4 — Habitat damage", RED, Inches(6.7), Inches(4.45),
     "Mass tourism: coral bleaching from sunscreen, footpath erosion in National Parks, water shortages where resorts use 5–10× more water per person than locals (Costa del Sol)."),
]
for ttl, col, lx, ly, body in quad:
    card(s, lx, ly, Inches(5.95), Inches(1.7), fill=LIGHT, border=col)
    add_text(s, lx + Inches(0.2), ly + Inches(0.1), Inches(5.5), Inches(0.4),
             ttl, size=12, bold=True, color=col)
    add_text(s, lx + Inches(0.2), ly + Inches(0.45), Inches(5.5), Inches(1.2),
             body, size=11, color=DARK)
# Judgement
card(s, Inches(0.7), Inches(6.25), Inches(11.95), Inches(0.95), fill=ORANGE)
add_text(s, Inches(0.9), Inches(6.32), Inches(11.5), Inches(0.4),
         "JUDGEMENT", size=11, bold=True, color=WHITE)
add_text(s, Inches(0.9), Inches(6.6), Inches(11.5), Inches(0.6),
         '"On balance, the statement is too strong. Benefits in Fig 8a are real but local; environmental damage in Fig 8b is global, long-term, accelerating. '
         'Tourism\'s positives only outweigh the negatives if it is carefully managed — and often it isn\'t."',
         size=11, color=WHITE)

# Slide 17 — Quick comparison table
s = prs.slides.add_slide(BLANK)
header(s, "QUICK COMPARISON", "6 vs 8 vs 12 marks at a glance")
rows = [
    ("",         "6 MARK",          "8 MARK",                "12 MARK"),
    ("Command",  "Explain",         "Analyse / Assess",      "Discuss / Evaluate"),
    ("Resource?","Sometimes",       "Yes — always",          "Yes — TWO of them"),
    ("Structure","Two triples",     "PEEL × 3 + judge",      "Intro + 2 For + 2 Against + judge"),
    ("Own knowledge","Required",    "Required",              "Required (4 marks of it!)"),
    ("Judgement?","Optional",       "YES",                   "YES — essential"),
    ("Time",     "6–7 min",         "10–12 min",             "18–20 min"),
    ("Length",   "~150 words",      "~250 words",            "~400 words"),
]
col_widths = [Inches(2.4), Inches(3.0), Inches(3.0), Inches(3.55)]
col_x = [Inches(0.7)]
for w in col_widths[:-1]:
    col_x.append(col_x[-1] + w)
y = Inches(1.7)
for ri, row in enumerate(rows):
    is_header = ri == 0
    fill = NAVY if is_header else (LIGHT if ri % 2 == 0 else WHITE)
    rh = Inches(0.55) if is_header else Inches(0.55)
    for ci, (val, w, x) in enumerate(zip(row, col_widths, col_x)):
        cell = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, y, w, rh)
        cell.fill.solid(); cell.fill.fore_color.rgb = fill
        cell.line.color.rgb = RGBColor(0xCC, 0xCC, 0xCC); cell.shadow.inherit = False
        text_color = WHITE if is_header else (NAVY if ci == 0 else DARK)
        bold = is_header or ci == 0
        size = 14 if is_header else 13
        add_text(s, x + Inches(0.15), y + Inches(0.13), w - Inches(0.2), rh,
                 val, size=size, bold=bold, color=text_color)
    y += Inches(0.55) if is_header else Inches(0.55)

# Slide 18 — Top mistakes
s = prs.slides.add_slide(BLANK)
header(s, "AVOID THESE", "The 11 biggest mistakes (from examiner reports)")
mistakes = [
    "Ignoring the command word.",
    "Lifting from the resource without explaining it.",
    "Only using own knowledge — ignoring the resource.",
    "Defining a term instead of EXPLAINING how it works.",
    "Listing 3 shallow points instead of developing 1 deeply.",
    "Confusing similar ideas (e.g. weathering vs erosion).",
    "Stating formation conditions when asked for characteristics.",
    "Mirror-image advantage / disadvantage answers.",
    "Forgetting the judgement at the end.",
    "Answering the WRONG fieldwork question.",
    "Not naming a country / case study when asked for one.",
]
left_items = mistakes[:6]
right_items = mistakes[6:]
y = Inches(1.8)
for i, it in enumerate(left_items, 1):
    card(s, Inches(0.7), y, Inches(5.95), Inches(0.7), fill=LIGHT)
    badge = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(0.85), y + Inches(0.15),
                                Inches(0.4), Inches(0.4))
    badge.fill.solid(); badge.fill.fore_color.rgb = RED; badge.line.fill.background()
    add_text(s, Inches(0.85), y + Inches(0.18), Inches(0.4), Inches(0.4),
             str(i), size=12, bold=True, color=WHITE, align="center")
    add_text(s, Inches(1.4), y + Inches(0.18), Inches(5.2), Inches(0.5),
             it, size=12, color=DARK)
    y += Inches(0.78)
y = Inches(1.8)
for i, it in enumerate(right_items, 7):
    card(s, Inches(6.7), y, Inches(5.95), Inches(0.7), fill=LIGHT)
    badge = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(6.85), y + Inches(0.15),
                                Inches(0.4), Inches(0.4))
    badge.fill.solid(); badge.fill.fore_color.rgb = RED; badge.line.fill.background()
    add_text(s, Inches(6.85), y + Inches(0.18), Inches(0.4), Inches(0.4),
             str(i), size=12, bold=True, color=WHITE, align="center")
    add_text(s, Inches(7.4), y + Inches(0.18), Inches(5.2), Inches(0.5),
             it, size=12, color=DARK)
    y += Inches(0.78)

# Slide 19 — Exam day routine
s = prs.slides.add_slide(BLANK)
header(s, "ON EXAM DAY", "Your 60-second routine — then write")
sections = [
    ("BEFORE YOU WRITE  ·  60 seconds", TEAL, [
        "Underline the command word.",
        'Underline topic & limits ("physical factors", "in a developing country").',
        "Read the resource heading + axes / labels.",
        "Jot 3 points (8-mark) or 4 points (12-mark) in the margin.",
        "Decide your judgement BEFORE you start writing.",
    ]),
    ("WHILE YOU WRITE", ORANGE, [
        'Open with a sentence that signals your structure ("Three main factors…").',
        "One paragraph per point. One piece of resource evidence per paragraph.",
        'One connective per paragraph: "because", "this means", "as a result", "however".',
    ]),
    ("AFTER YOU WRITE", NAVY, [
        "Re-read the question. Did you answer THAT question (not a similar one)?",
        "Did you write a judgement?",
    ]),
]
y = Inches(1.7)
for ttl, col, items in sections:
    h = Inches(0.5 + 0.4 * len(items) + 0.3)
    card(s, Inches(0.7), y, Inches(11.95), h, fill=LIGHT, border=col)
    bar = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.7), y, Inches(0.2), h)
    bar.fill.solid(); bar.fill.fore_color.rgb = col; bar.line.fill.background(); bar.shadow.inherit = False
    add_text(s, Inches(1.05), y + Inches(0.12), Inches(11), Inches(0.4),
             ttl, size=14, bold=True, color=col)
    add_bullets(s, Inches(1.05), y + Inches(0.55), Inches(11), h - Inches(0.7),
                items, size=12, color=DARK, bullet="▸", spacing=1)
    y += h + Inches(0.15)

# Slide 20 — One last thing / closing
s = prs.slides.add_slide(BLANK)
add_bg(s, NAVY)
add_band(s, Inches(0), Inches(0.45), ORANGE)
add_band(s, SH - Inches(0.45), Inches(0.45), TEAL)
add_text(s, Inches(0.8), Inches(0.7), Inches(11.5), Inches(0.6),
         "ONE LAST THING", size=18, bold=True, color=ORANGE)
add_text(s, Inches(0.8), Inches(1.3), Inches(11.5), Inches(1.2),
         "Top grades aren't won by knowing the most facts.",
         size=30, bold=True, color=WHITE)
add_text(s, Inches(0.8), Inches(2.4), Inches(11.5), Inches(0.6),
         "They're won by students who do these four things:",
         size=18, color=WHITE)
stars = [
    ("★", "Read the question carefully."),
    ("★", "Use the resource intelligently."),
    ("★", "Bring in their own knowledge."),
    ("★", "Finish with a clear judgement."),
]
y = Inches(3.3)
for icon, txt in stars:
    add_text(s, Inches(1.2), y, Inches(0.6), Inches(0.6),
             icon, size=28, color=ORANGE)
    add_text(s, Inches(1.9), y + Inches(0.05), Inches(10.5), Inches(0.6),
             txt, size=22, color=WHITE)
    y += Inches(0.6)
add_text(s, Inches(0.8), Inches(6.4), Inches(11.5), Inches(0.5),
         "You don't need to be a genius — you need a structure and a bit of practice.",
         size=16, color=TEAL)
add_text(s, Inches(0.8), Inches(6.8), Inches(11.5), Inches(0.5),
         "You've got this. Good luck.",
         size=16, bold=True, color=WHITE)

out = "/home/user/SME/lesson_6_8_12_mark_questions.pptx"
prs.save(out)
print("WROTE", out, "slides:", len(prs.slides.__iter__.__self__._sldIdLst))
