"""Build a student-friendly, colourful PDF revision guide for iGCSE Geography."""

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm, mm
from reportlab.platypus import (
    BaseDocTemplate,
    Frame,
    KeepTogether,
    PageBreak,
    PageTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
)

OUTPUT_PATH = "/home/user/SME/iGCSE_Geography_Revision_Guide.pdf"

# ---------- Colour palette (cheerful but readable) ----------
NAVY = colors.HexColor("#0B3D91")
TEAL = colors.HexColor("#0F8A8A")
CORAL = colors.HexColor("#E8595A")
SUNSHINE = colors.HexColor("#F5B700")
LEAF = colors.HexColor("#3FA34D")
LAVENDER = colors.HexColor("#7E5BEF")
INK = colors.HexColor("#1F2937")
PAPER = colors.HexColor("#FFFDF7")
SOFT_YELLOW = colors.HexColor("#FFF6D5")
SOFT_PINK = colors.HexColor("#FFE4E4")
SOFT_GREEN = colors.HexColor("#E2F5E5")
SOFT_BLUE = colors.HexColor("#E1ECFB")
SOFT_PURPLE = colors.HexColor("#EDE6FB")
RULE_GREY = colors.HexColor("#D9D5C8")


def header_footer(canvas, doc):
    canvas.saveState()
    width, height = A4

    # Top colour band
    canvas.setFillColor(NAVY)
    canvas.rect(0, height - 1.4 * cm, width, 1.4 * cm, stroke=0, fill=1)
    canvas.setFillColor(SUNSHINE)
    canvas.rect(0, height - 1.55 * cm, width, 0.15 * cm, stroke=0, fill=1)

    canvas.setFillColor(colors.white)
    canvas.setFont("Helvetica-Bold", 11)
    canvas.drawString(1.6 * cm, height - 0.95 * cm, "iGCSE Geography (Edexcel 4GE1)")
    canvas.setFont("Helvetica", 10)
    canvas.drawRightString(
        width - 1.6 * cm, height - 0.95 * cm, "Smashing 6, 8 & 12 Mark Questions"
    )

    # Bottom colour band
    canvas.setFillColor(NAVY)
    canvas.rect(0, 0, width, 0.9 * cm, stroke=0, fill=1)
    canvas.setFillColor(SUNSHINE)
    canvas.rect(0, 0.9 * cm, width, 0.1 * cm, stroke=0, fill=1)
    canvas.setFillColor(colors.white)
    canvas.setFont("Helvetica", 9)
    canvas.drawString(1.6 * cm, 0.32 * cm, "Your Revision Guide")
    canvas.drawRightString(width - 1.6 * cm, 0.32 * cm, f"Page {doc.page}")

    canvas.restoreState()


# ---------- Styles ----------
styles = getSampleStyleSheet()

H_TITLE = ParagraphStyle(
    "HTitle",
    parent=styles["Title"],
    fontName="Helvetica-Bold",
    fontSize=30,
    leading=34,
    textColor=NAVY,
    alignment=TA_CENTER,
    spaceAfter=8,
)

H_SUB = ParagraphStyle(
    "HSub",
    parent=styles["Normal"],
    fontName="Helvetica-Bold",
    fontSize=14,
    leading=18,
    textColor=CORAL,
    alignment=TA_CENTER,
    spaceAfter=4,
)

H_SUB2 = ParagraphStyle(
    "HSub2",
    parent=styles["Normal"],
    fontName="Helvetica",
    fontSize=12,
    leading=15,
    textColor=INK,
    alignment=TA_CENTER,
    spaceAfter=20,
)

H1 = ParagraphStyle(
    "H1",
    parent=styles["Heading1"],
    fontName="Helvetica-Bold",
    fontSize=20,
    leading=24,
    textColor=colors.white,
    spaceBefore=4,
    spaceAfter=4,
    leftIndent=8,
)

H2 = ParagraphStyle(
    "H2",
    parent=styles["Heading2"],
    fontName="Helvetica-Bold",
    fontSize=15,
    leading=18,
    textColor=NAVY,
    spaceBefore=10,
    spaceAfter=4,
)

H3 = ParagraphStyle(
    "H3",
    parent=styles["Heading3"],
    fontName="Helvetica-Bold",
    fontSize=12,
    leading=15,
    textColor=TEAL,
    spaceBefore=8,
    spaceAfter=2,
)

BODY = ParagraphStyle(
    "Body",
    parent=styles["Normal"],
    fontName="Helvetica",
    fontSize=11,
    leading=15,
    textColor=INK,
    spaceAfter=6,
    alignment=TA_LEFT,
)

BODY_TIGHT = ParagraphStyle(
    "BodyTight",
    parent=BODY,
    spaceAfter=2,
)

BULLET = ParagraphStyle(
    "Bullet",
    parent=BODY,
    leftIndent=18,
    bulletIndent=4,
    spaceAfter=3,
)

CHECK = ParagraphStyle(
    "Check",
    parent=BODY,
    leftIndent=18,
    bulletIndent=2,
    spaceAfter=3,
    fontName="Helvetica",
)

QUOTE_GOOD = ParagraphStyle(
    "QuoteGood",
    parent=BODY,
    leftIndent=10,
    rightIndent=10,
    textColor=colors.HexColor("#1F6F3D"),
    fontName="Helvetica-Oblique",
    spaceAfter=4,
)

QUOTE_BAD = ParagraphStyle(
    "QuoteBad",
    parent=BODY,
    leftIndent=10,
    rightIndent=10,
    textColor=colors.HexColor("#A12121"),
    fontName="Helvetica-Oblique",
    spaceAfter=4,
)

WHITE_BOLD = ParagraphStyle(
    "WhiteBold",
    parent=BODY,
    fontName="Helvetica-Bold",
    fontSize=11,
    textColor=colors.white,
    leading=14,
)


# ---------- Helpers ----------
def section_banner(text, bg=NAVY):
    """Big coloured banner for the major section dividers."""
    p = Paragraph(text, H1)
    t = Table([[p]], colWidths=[17.4 * cm])
    t.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), bg),
                ("LEFTPADDING", (0, 0), (-1, -1), 12),
                ("RIGHTPADDING", (0, 0), (-1, -1), 12),
                ("TOPPADDING", (0, 0), (-1, -1), 8),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
                ("LINEBELOW", (0, 0), (-1, -1), 3, SUNSHINE),
            ]
        )
    )
    return t


def callout_box(title, body_flowables, bg=SOFT_YELLOW, border=SUNSHINE, title_color=CORAL):
    title_style = ParagraphStyle(
        "CalloutTitle",
        parent=BODY,
        fontName="Helvetica-Bold",
        fontSize=12,
        textColor=title_color,
        spaceAfter=4,
    )
    cell = [Paragraph(title, title_style)] + body_flowables
    t = Table([[cell]], colWidths=[17.4 * cm])
    t.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), bg),
                ("BOX", (0, 0), (-1, -1), 1.2, border),
                ("LINEBEFORE", (0, 0), (-1, -1), 5, border),
                ("LEFTPADDING", (0, 0), (-1, -1), 12),
                ("RIGHTPADDING", (0, 0), (-1, -1), 12),
                ("TOPPADDING", (0, 0), (-1, -1), 10),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 10),
            ]
        )
    )
    return KeepTogether(t)


def bullets(items, style=BULLET, marker="•"):
    return [Paragraph(f"{marker} {x}", style) for x in items]


def checks(items):
    return [Paragraph(f"☐ {x}", CHECK) for x in items]


def numbered(items):
    return [Paragraph(f"<b>{i + 1}.</b> {x}", BULLET) for i, x in enumerate(items)]


# ---------- Build content ----------
story = []

# Cover
story.append(Spacer(1, 1.5 * cm))
story.append(Paragraph("YOUR REVISION GUIDE", H_TITLE))
story.append(Spacer(1, 4))
story.append(
    Paragraph("How to Smash 6, 8 and 12 Mark Questions", H_SUB)
)
story.append(
    Paragraph("iGCSE Geography (Edexcel 4GE1) &nbsp;&nbsp;|&nbsp;&nbsp; Paper 1 &amp; Paper 2", H_SUB2)
)

# Hero callout — read this first
story.append(
    callout_box(
        "HEY — READ THIS FIRST (it'll save you marks)",
        [
            Paragraph(
                "The 6, 8 and 12 mark questions are where most of your grade is won or lost.",
                BODY,
            ),
            Paragraph(
                "Examiners look at thousands of papers every year and they keep saying the same four things:",
                BODY,
            ),
            *numbered(
                [
                    "“They didn't answer the command word.”",
                    "“They just described the resource — they didn't analyse it.”",
                    "“They forgot to add their own knowledge.”",
                    "“They didn't write a conclusion / judgement.”",
                ]
            ),
            Paragraph(
                "<b>Fix these four things and your grade will go up.</b> That's the secret. "
                "This guide shows you EXACTLY how, with structures you can copy in the exam.",
                BODY,
            ),
        ],
        bg=SOFT_YELLOW,
        border=SUNSHINE,
        title_color=CORAL,
    )
)

story.append(PageBreak())

# ---------- The 4 Rules ----------
story.append(section_banner("THE 4 RULES THAT APPLY TO EVERYTHING", bg=NAVY))
story.append(Spacer(1, 8))

# Rule 1 — Command words table
story.append(Paragraph("Rule 1 — Underline the Command Word", H2))
story.append(
    Paragraph(
        "The first thing you do is <b>underline the command word</b>. "
        "Different command words want different things — treat them all the same and you "
        "lose marks. Every time.",
        BODY,
    )
)

cmd_data = [
    ["Command", "What it wants"],
    ["Explain", "Give reasons. WHY does it happen?"],
    ["Suggest", "Give a sensible reason (you might not be 100% sure)."],
    ["Analyse", "Break it down + show how things connect + judge."],
    ["Assess", "Which factor matters MOST? Decide."],
    ["Evaluate", "Strengths AND weaknesses + final verdict."],
    ["Discuss", "Argue both sides + take a position."],
]
cmd_table = Table(cmd_data, colWidths=[3.4 * cm, 14.0 * cm])
cmd_table.setStyle(
    TableStyle(
        [
            ("BACKGROUND", (0, 0), (-1, 0), TEAL),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("FONTNAME", (0, 1), (0, -1), "Helvetica-Bold"),
            ("TEXTCOLOR", (0, 1), (0, -1), NAVY),
            ("ROWBACKGROUNDS", (0, 1), (-1, -1), [SOFT_BLUE, colors.white]),
            ("FONTSIZE", (0, 0), (-1, -1), 11),
            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
            ("LEFTPADDING", (0, 0), (-1, -1), 8),
            ("RIGHTPADDING", (0, 0), (-1, -1), 8),
            ("TOPPADDING", (0, 0), (-1, -1), 6),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
            ("BOX", (0, 0), (-1, -1), 0.6, NAVY),
            ("LINEBELOW", (0, 0), (-1, 0), 1, NAVY),
        ]
    )
)
story.append(cmd_table)
story.append(Spacer(1, 10))

# Rule 2
story.append(Paragraph("Rule 2 — Use the Resource, but Don't Copy It", H2))
story.append(
    Paragraph(
        "The resource is your friend. But just copying it scores <b>ZERO</b>. "
        "The trick: <b>QUOTE</b> something specific (a number, a place, a feature) "
        "and then <b>EXPLAIN</b> what it means using your own knowledge.",
        BODY,
    )
)
story.append(
    callout_box(
        "Example",
        [
            Paragraph(
                "<b>Bad ✗:</b> “Egypt has 4,400 sunshine hours.” (Just copying — 0 marks.)",
                QUOTE_BAD,
            ),
            Paragraph(
                "<b>Good ✓:</b> “Egypt has 4,400 sunshine hours per year, which means very high "
                "evaporation rates and reduced surface water — making water shortages worse.” "
                "(Quote + explain = marks.)",
                QUOTE_GOOD,
            ),
        ],
        bg=SOFT_GREEN,
        border=LEAF,
        title_color=LEAF,
    )
)

# Rule 3
story.append(Paragraph("Rule 3 — Blend Two Ingredients", H2))
story.append(
    Paragraph(
        "Examiners want to see <b>BOTH</b>:",
        BODY,
    )
)
story.extend(
    bullets(
        [
            "Your own knowledge (case studies, processes, theory)",
            "The resource (data, photos, maps)",
        ]
    )
)
story.append(Paragraph("Only doing one of them = stuck in Level 2 forever.", BODY))

# Rule 4
story.append(Paragraph("Rule 4 — Always Write a Judgement", H2))
story.append(
    Paragraph(
        "The last sentence matters more than you think. Even on “analyse”, a final sentence "
        "that links back to the question can lift you into <b>Level 3</b>. "
        "For “assess” / “evaluate” / “discuss” — <b>no judgement = no top marks</b>. Simple as that.",
        BODY,
    )
)

story.append(PageBreak())

# ---------- PART 1 — 6 MARKS ----------
story.append(section_banner("PART 1 — THE 6 MARK QUESTION", bg=LEAF))
story.append(Spacer(1, 8))

story.append(Paragraph("What Does It Look Like?", H2))
story.append(
    Paragraph(
        "Usually: <b>“Explain TWO reasons why…”</b> or <b>“Explain TWO ways…”</b><br/>"
        "Worth 6 marks = 3 marks per reason = <b>TWO TRIPLES</b>. "
        "You'll see this in Section A of both papers.",
        BODY,
    )
)

story.append(Paragraph("The Structure: “Two Triples”", H2))
story.append(Paragraph("For EACH of your two reasons:", BODY))
triple_data = [
    ["STEP 1", "Say it", "the geographical idea"],
    ["STEP 2", "Explain it", "HOW it works"],
    ["STEP 3", "Link it", "back to the question"],
]
triple_table = Table(triple_data, colWidths=[2.4 * cm, 4.0 * cm, 11.0 * cm])
triple_table.setStyle(
    TableStyle(
        [
            ("BACKGROUND", (0, 0), (0, -1), LEAF),
            ("TEXTCOLOR", (0, 0), (0, -1), colors.white),
            ("FONTNAME", (0, 0), (0, -1), "Helvetica-Bold"),
            ("FONTNAME", (1, 0), (1, -1), "Helvetica-Bold"),
            ("TEXTCOLOR", (1, 0), (1, -1), NAVY),
            ("BACKGROUND", (1, 0), (-1, -1), SOFT_GREEN),
            ("FONTSIZE", (0, 0), (-1, -1), 11),
            ("LEFTPADDING", (0, 0), (-1, -1), 10),
            ("RIGHTPADDING", (0, 0), (-1, -1), 10),
            ("TOPPADDING", (0, 0), (-1, -1), 8),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
            ("BOX", (0, 0), (-1, -1), 0.6, LEAF),
            ("INNERGRID", (0, 0), (-1, -1), 0.4, colors.white),
            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ]
    )
)
story.append(triple_table)
story.append(Spacer(1, 4))
story.append(Paragraph("Three sentences. Done. Move on.", BODY))

# Worked example
story.append(
    callout_box(
        "WORKED EXAMPLE",
        [
            Paragraph(
                "<b>Question:</b> “Explain two ways tourism can have a negative impact on rural areas.” (6)",
                BODY,
            ),
            Paragraph("<b>Reason 1 — Air pollution</b>", H3),
            Paragraph(
                "“Tourists travel to rural areas in cars and coaches, increasing traffic. "
                "This raises emissions of CO₂ and nitrogen oxides in places that previously had clean air. "
                "This worsens air quality for residents and damages local ecosystems — a clear negative impact.”",
                QUOTE_GOOD,
            ),
            Paragraph("<b>Reason 2 — Footpath erosion</b>", H3),
            Paragraph(
                "“Honeypot sites attract thousands of walkers along the same trails. "
                "Trampling compacts the soil, kills vegetation and exposes bare earth which then washes away in heavy rain. "
                "The landscape is permanently scarred — another negative environmental impact.”",
                QUOTE_GOOD,
            ),
        ],
        bg=SOFT_BLUE,
        border=NAVY,
        title_color=NAVY,
    )
)

# Checklist
story.append(
    callout_box(
        "✅ Checklist for 6 marks",
        checks(
            [
                "Two reasons that are clearly DIFFERENT (not the same idea twice)",
                "Each one developed in 3 sentences",
                "Specific words (not “pollution” — say “chemical runoff from factories”)",
                "Each reason ends by linking back to the question",
            ]
        ),
        bg=SOFT_GREEN,
        border=LEAF,
        title_color=LEAF,
    )
)

# Avoid
story.append(
    callout_box(
        "⚠ What to Avoid (examiners' top moans)",
        bullets(
            [
                "Naming a thing then defining it instead of EXPLAINING how it works.",
                "Writing the same point twice with different wording.",
                "Vague answers — “tourism is bad for the environment”. Why? How?",
            ]
        ),
        bg=SOFT_PINK,
        border=CORAL,
        title_color=CORAL,
    )
)

story.append(PageBreak())

# ---------- PART 2 — 8 MARKS ----------
story.append(section_banner("PART 2 — THE 8 MARK QUESTION", bg=TEAL))
story.append(Spacer(1, 8))

story.append(Paragraph("What Does It Look Like?", H2))
story.append(
    Paragraph(
        "A resource (graph / photo / table / map) plus the command word "
        "<b>ANALYSE</b> (Section A) or <b>ASSESS</b> (Section C, Paper 2).",
        BODY,
    )
)

story.append(Paragraph("The Big Idea — Marks Split", H2))
split_data = [
    ["4 marks", "Using the RESOURCE well", "AO4"],
    ["4 marks", "Using YOUR OWN KNOWLEDGE well", "AO2 / AO3"],
]
split_table = Table(split_data, colWidths=[3.0 * cm, 11.0 * cm, 3.4 * cm])
split_table.setStyle(
    TableStyle(
        [
            ("BACKGROUND", (0, 0), (0, -1), CORAL),
            ("BACKGROUND", (-1, 0), (-1, -1), LAVENDER),
            ("TEXTCOLOR", (0, 0), (0, -1), colors.white),
            ("TEXTCOLOR", (-1, 0), (-1, -1), colors.white),
            ("FONTNAME", (0, 0), (-1, -1), "Helvetica-Bold"),
            ("BACKGROUND", (1, 0), (1, -1), SOFT_YELLOW),
            ("ALIGN", (0, 0), (-1, -1), "CENTER"),
            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
            ("LEFTPADDING", (0, 0), (-1, -1), 8),
            ("RIGHTPADDING", (0, 0), (-1, -1), 8),
            ("TOPPADDING", (0, 0), (-1, -1), 8),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
            ("INNERGRID", (0, 0), (-1, -1), 0.4, colors.white),
            ("BOX", (0, 0), (-1, -1), 0.6, NAVY),
        ]
    )
)
story.append(split_table)
story.append(Spacer(1, 4))
story.append(Paragraph("Do only one of those? Maximum Level 2.", BODY))

# PEEL structure
story.append(Paragraph("The Structure: PEEL × 3 + Judge", H2))
story.append(
    Paragraph(
        "<b>Open with:</b> “There are three main reasons…” (or factors / impacts / etc.)<br/>"
        "Then for each of three points, write a paragraph:",
        BODY,
    )
)
peel_data = [
    ["P", "POINT", "the geographical reason in your own words"],
    ["E", "EVIDENCE", "from the resource (a specific number, place, feature)"],
    ["E", "EXPLAIN", "with your own knowledge (the WHY behind it)"],
    ["L", "LINK", "back to the question"],
]
peel_table = Table(peel_data, colWidths=[1.2 * cm, 3.0 * cm, 13.2 * cm])
peel_table.setStyle(
    TableStyle(
        [
            ("BACKGROUND", (0, 0), (0, -1), TEAL),
            ("TEXTCOLOR", (0, 0), (0, -1), colors.white),
            ("FONTNAME", (0, 0), (0, -1), "Helvetica-Bold"),
            ("FONTSIZE", (0, 0), (0, -1), 16),
            ("ALIGN", (0, 0), (0, -1), "CENTER"),
            ("FONTNAME", (1, 0), (1, -1), "Helvetica-Bold"),
            ("TEXTCOLOR", (1, 0), (1, -1), NAVY),
            ("BACKGROUND", (1, 0), (-1, -1), SOFT_BLUE),
            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
            ("LEFTPADDING", (0, 0), (-1, -1), 10),
            ("RIGHTPADDING", (0, 0), (-1, -1), 10),
            ("TOPPADDING", (0, 0), (-1, -1), 7),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
            ("INNERGRID", (0, 0), (-1, -1), 0.4, colors.white),
            ("BOX", (0, 0), (-1, -1), 0.6, TEAL),
        ]
    )
)
story.append(peel_table)
story.append(Spacer(1, 6))
story.append(
    Paragraph(
        "<b>Finish with</b> a JUDGEMENT — which one matters most, or what's the overall pattern?",
        BODY,
    )
)

story.append(PageBreak())

# Worked example for 8 marks
story.append(
    callout_box(
        "WORKED EXAMPLE — 8 mark question",
        [
            Paragraph(
                "<b>Question:</b> “Analyse the reasons why some countries face severe water shortages.” (8) [Paper 1]",
                BODY,
            ),
            Paragraph(
                "<b>Opening:</b> “Three factors explain severe water shortages: climate, population, and infrastructure.”",
                BODY,
            ),
            Paragraph("Paragraph 1 — Climate", H3),
            Paragraph(
                "<b>POINT:</b> Some countries are in arid zones with high evaporation.<br/>"
                "<b>EVIDENCE:</b> “The resource shows Egypt has 4,400 sunshine hours per year.”<br/>"
                "<b>EXPLAIN:</b> “Intense solar radiation rapidly evaporates surface water and rainfall is too low to recharge aquifers — a physical cause that can't easily be reversed.”<br/>"
                "<b>LINK:</b> “So countries in this climate face permanent water deficit.”",
                BODY,
            ),
            Paragraph("Paragraph 2 — Population", H3),
            Paragraph(
                "<b>POINT:</b> Rapid population growth puts huge demand on a fixed water supply.<br/>"
                "<b>EVIDENCE:</b> “The graph shows Country X's population doubled between 1990 and 2020.”<br/>"
                "<b>EXPLAIN:</b> “More people means more domestic, agricultural and industrial use. Per-capita supply drops below the 1,700 m³/year water-stress threshold.”<br/>"
                "<b>LINK:</b> “So even with rainfall, supply can't keep up — this is a human cause.”",
                BODY,
            ),
            Paragraph("Paragraph 3 — Infrastructure", H3),
            Paragraph(
                "<b>POINT:</b> Weak infrastructure means water is lost before it reaches users.<br/>"
                "<b>EVIDENCE:</b> “The map shows the worst-affected countries are lower-income.”<br/>"
                "<b>EXPLAIN:</b> “Up to 40% of treated water is lost through leaking pipes, and without dams, seasonal rainfall can't be stored for the dry season.”<br/>"
                "<b>LINK:</b> “This turns physical scarcity into economic scarcity.”",
                BODY,
            ),
            Paragraph("Judgement", H3),
            Paragraph(
                "“Climate is the underlying cause, but population pressure decides how severe the shortage feels — "
                "so the worst shortages happen where rapid growth meets an arid climate.”",
                QUOTE_GOOD,
            ),
        ],
        bg=SOFT_BLUE,
        border=NAVY,
        title_color=NAVY,
    )
)

# Levels table
story.append(Paragraph("What Moves You Up the Levels?", H2))
levels_data = [
    ["Level", "Marks", "What it looks like"],
    [
        "Level 1",
        "1–3",
        "You described the resource. Listed a few unconnected ideas. No depth.",
    ],
    [
        "Level 2",
        "4–6",
        "You explained some things. Used the resource a bit. But your points are separate — they don't connect.",
    ],
    [
        "Level 3",
        "7–8",
        "Connected ideas together. Used the resource AND your own knowledge throughout. Finished with a clear judgement.",
    ],
]
levels_table = Table(levels_data, colWidths=[2.2 * cm, 1.7 * cm, 13.5 * cm])
levels_table.setStyle(
    TableStyle(
        [
            ("BACKGROUND", (0, 0), (-1, 0), NAVY),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("BACKGROUND", (0, 1), (-1, 1), SOFT_PINK),
            ("BACKGROUND", (0, 2), (-1, 2), SOFT_YELLOW),
            ("BACKGROUND", (0, 3), (-1, 3), SOFT_GREEN),
            ("FONTNAME", (0, 1), (1, -1), "Helvetica-Bold"),
            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
            ("LEFTPADDING", (0, 0), (-1, -1), 8),
            ("RIGHTPADDING", (0, 0), (-1, -1), 8),
            ("TOPPADDING", (0, 0), (-1, -1), 7),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
            ("BOX", (0, 0), (-1, -1), 0.6, NAVY),
            ("INNERGRID", (0, 0), (-1, -1), 0.3, colors.white),
        ]
    )
)
story.append(levels_table)
story.append(Spacer(1, 8))

story.append(
    callout_box(
        "✅ Checklist for 8 marks",
        checks(
            [
                "Used the resource at LEAST 3 times with specific evidence",
                "Used your own knowledge at LEAST 3 times (process / case study / theory)",
                "Did NOT just copy / paraphrase the resource",
                "Linked each point back to the question",
                "Wrote a final judgement (this is the one most students forget)",
            ]
        ),
        bg=SOFT_GREEN,
        border=LEAF,
        title_color=LEAF,
    )
)

story.append(
    callout_box(
        "⚠ What to Avoid (examiners' top moans — every year)",
        bullets(
            [
                "“They just described what was shown in the resource.”",
                "“They lifted text directly — no credit given.”",
                "“Lots of own knowledge but no resource use” (or vice versa).",
                "“No analysis — they couldn't move beyond Level 2.”",
            ]
        ),
        bg=SOFT_PINK,
        border=CORAL,
        title_color=CORAL,
    )
)

story.append(PageBreak())

# ---------- PART 3 — 12 MARKS ----------
story.append(section_banner("PART 3 — THE 12 MARK QUESTION (Paper 2 only)", bg=LAVENDER))
story.append(Spacer(1, 8))

story.append(Paragraph("What Does It Look Like?", H2))
story.append(
    Paragraph(
        "Section C, Paper 2 (Q7f / 8f / 9g). A <b>STATEMENT</b> followed by "
        "<b>“DISCUSS”</b> or <b>“EVALUATE”</b>. <b>TWO resources</b> are given.",
        BODY,
    )
)
story.append(
    callout_box(
        "Examples you might see",
        [
            Paragraph(
                "“The positive impacts of tourism outweigh the impacts on the environment. <b>Discuss.</b>”",
                QUOTE_GOOD,
            ),
            Paragraph(
                "“Countries that have caused the most climate change should lead efforts to combat it. <b>Discuss.</b>”",
                QUOTE_GOOD,
            ),
        ],
        bg=SOFT_PURPLE,
        border=LAVENDER,
        title_color=LAVENDER,
    )
)

story.append(Paragraph("The Big Idea — It's a Mini Essay", H2))
mini_data = [
    ["4 marks", "Your OWN KNOWLEDGE (case studies, theory, examples)", "AO2"],
    ["4 marks", "APPLYING knowledge to the issue and resources", "AO3"],
    ["4 marks", "Using BOTH RESOURCES skilfully", "AO4"],
]
mini_table = Table(mini_data, colWidths=[2.4 * cm, 12.0 * cm, 3.0 * cm])
mini_table.setStyle(
    TableStyle(
        [
            ("BACKGROUND", (0, 0), (0, -1), CORAL),
            ("BACKGROUND", (-1, 0), (-1, -1), LAVENDER),
            ("BACKGROUND", (1, 0), (1, -1), SOFT_PURPLE),
            ("TEXTCOLOR", (0, 0), (0, -1), colors.white),
            ("TEXTCOLOR", (-1, 0), (-1, -1), colors.white),
            ("FONTNAME", (0, 0), (-1, -1), "Helvetica-Bold"),
            ("ALIGN", (0, 0), (0, -1), "CENTER"),
            ("ALIGN", (-1, 0), (-1, -1), "CENTER"),
            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
            ("LEFTPADDING", (0, 0), (-1, -1), 10),
            ("RIGHTPADDING", (0, 0), (-1, -1), 10),
            ("TOPPADDING", (0, 0), (-1, -1), 8),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
            ("INNERGRID", (0, 0), (-1, -1), 0.4, colors.white),
            ("BOX", (0, 0), (-1, -1), 0.6, NAVY),
        ]
    )
)
story.append(mini_table)
story.append(Spacer(1, 6))
story.append(
    callout_box(
        "💡 Examiner truth-bomb",
        [
            Paragraph(
                "Edexcel say it directly: <b>“You cannot get full marks from the resource alone.”</b>",
                BODY,
            ),
            Paragraph(
                "Translation: <b>bring case studies. Bring named examples. Bring stuff the resource doesn't show.</b>",
                BODY,
            ),
        ],
        bg=SOFT_YELLOW,
        border=SUNSHINE,
        title_color=CORAL,
    )
)

story.append(Paragraph("The Structure: Intro + 2 For + 2 Against + Judge", H2))
struct_data = [
    ["Intro", "1–2 sentences", "Define the key term. Say which resources you'll use. Hint at your position."],
    ["FOR ¶1", "Argument supporting it", "Evidence from RESOURCE 1 + own knowledge case study + link."],
    ["FOR ¶2", "Another supporting point", "Evidence from RESOURCE 2 + a different piece of own knowledge."],
    ["AGAINST ¶3", "Counter-argument", "Evidence from either resource OR own knowledge + develop."],
    ["AGAINST ¶4", "Another counter point", "New point. New evidence. New development."],
    ["Judgement", "2–4 sentences (DO NOT SKIP)", "Take a clear position. Justify it. Refer back to BOTH resources."],
]
struct_table = Table(struct_data, colWidths=[3.0 * cm, 4.4 * cm, 10.0 * cm])
struct_table.setStyle(
    TableStyle(
        [
            ("BACKGROUND", (0, 0), (0, -1), LAVENDER),
            ("TEXTCOLOR", (0, 0), (0, -1), colors.white),
            ("FONTNAME", (0, 0), (0, -1), "Helvetica-Bold"),
            ("FONTNAME", (1, 0), (1, -1), "Helvetica-Bold"),
            ("TEXTCOLOR", (1, 0), (1, -1), NAVY),
            ("BACKGROUND", (1, 0), (-1, -1), SOFT_PURPLE),
            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
            ("LEFTPADDING", (0, 0), (-1, -1), 8),
            ("RIGHTPADDING", (0, 0), (-1, -1), 8),
            ("TOPPADDING", (0, 0), (-1, -1), 7),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
            ("INNERGRID", (0, 0), (-1, -1), 0.4, colors.white),
            ("BOX", (0, 0), (-1, -1), 0.6, LAVENDER),
        ]
    )
)
story.append(struct_table)
story.append(Spacer(1, 6))

story.append(
    callout_box(
        "Useful sentence starters",
        bullets(
            [
                "“Overall, the statement is largely correct because…”",
                "“On balance, this is only partly true — while X supports the statement, Y is more important.”",
                "“The evidence in Figure A is strong, but my own example of Z shows the opposite.”",
            ]
        ),
        bg=SOFT_BLUE,
        border=NAVY,
        title_color=NAVY,
    )
)

story.append(PageBreak())

# Worked 12-mark example
story.append(
    callout_box(
        "WORKED EXAMPLE — 12 mark question",
        [
            Paragraph(
                "<b>Question:</b> “The positive impacts of tourism outweigh the impacts on the environment. Discuss.” (12)",
                BODY,
            ),
            Paragraph("Intro", H3),
            Paragraph(
                "“Tourism brings huge economic benefits but also major environmental costs. "
                "This response will use Figure 8a (drivers of tourism growth) and Figure 8b "
                "(transport carbon emissions) to discuss both sides.”",
                QUOTE_GOOD,
            ),
            Paragraph("FOR ¶1 — Economic multiplier", H3),
            Paragraph(
                "Figure 8a shows tourist numbers rising fast due to budget airlines and paid leave. "
                "In Kenya, tourism contributes ~10% of GDP and 1.1 million jobs (own knowledge). "
                "That income funds schools, hospitals, infrastructure that wouldn't otherwise exist.",
                BODY,
            ),
            Paragraph("FOR ¶2 — Conservation funding", H3),
            Paragraph(
                "Park entry fees in the Maasai Mara fund anti-poaching patrols (own knowledge). "
                "Tourism actively <b>protects</b> some fragile environments.",
                BODY,
            ),
            Paragraph("AGAINST ¶3 — Aviation emissions", H3),
            Paragraph(
                "Figure 8b shows international aviation emissions rising sharply. "
                "Aviation is hard to decarbonise — long-haul flights to places like the Maldives "
                "have huge per-passenger CO₂ (own knowledge).",
                BODY,
            ),
            Paragraph("AGAINST ¶4 — Habitat damage", H3),
            Paragraph(
                "Mass tourism causes coral bleaching from sunscreen, footpath erosion in National Parks, "
                "and water shortages where resorts use 5–10× more water per person than locals "
                "(e.g. Costa del Sol, Spain — own knowledge).",
                BODY,
            ),
            Paragraph("Judgement", H3),
            Paragraph(
                "“On balance, the statement is too strong. The benefits in Figure 8a are real but local; "
                "the environmental damage in Figure 8b is global, long-term and accelerating. "
                "Tourism's positives only outweigh the negatives if it is carefully managed — and often it isn't.”",
                QUOTE_GOOD,
            ),
        ],
        bg=SOFT_PURPLE,
        border=LAVENDER,
        title_color=LAVENDER,
    )
)

story.append(
    callout_box(
        "✅ Checklist for 12 marks",
        checks(
            [
                "Used BOTH resources with specific evidence",
                "Brought in TWO pieces of own knowledge the resources don't show",
                "Wrote at least one developed FOR and one developed AGAINST paragraph",
                "Wrote a clear, supported final judgement",
                "Used “argument” connectives: “however”, “on the other hand”, “in contrast”, “overall”",
            ]
        ),
        bg=SOFT_GREEN,
        border=LEAF,
        title_color=LEAF,
    )
)

story.append(
    callout_box(
        "⚠ What to Avoid (examiners' top moans)",
        bullets(
            [
                "“Very weak — little explanation of ideas.”",
                "“They just described the resources.”",
                "“No own knowledge — they couldn't reach AO2 marks.”",
                "“Made a judgement but didn't support it.”",
                "“Argued only one side.”",
            ]
        ),
        bg=SOFT_PINK,
        border=CORAL,
        title_color=CORAL,
    )
)

story.append(PageBreak())

# ---------- Comparison Table ----------
story.append(section_banner("QUICK COMPARISON: 6 vs 8 vs 12 MARKS", bg=CORAL))
story.append(Spacer(1, 10))

cmp_data = [
    ["", "6 MARK", "8 MARK", "12 MARK"],
    ["Command word", "Explain", "Analyse / Assess", "Discuss / Evaluate"],
    ["Resource?", "Sometimes", "Yes — always", "Yes — TWO of them"],
    [
        "Structure",
        "Two triples",
        "PEEL × 3 + judge",
        "Intro + 2 For + 2 Against + judge",
    ],
    ["Own knowledge", "Required", "Required", "Required (4 marks of it!)"],
    ["Judgement?", "Optional", "YES", "YES — essential"],
    ["Time guide", "6–7 minutes", "10–12 minutes", "18–20 minutes"],
    ["Length guide", "~150 words", "~250 words", "~400 words"],
]
cmp_table = Table(cmp_data, colWidths=[3.6 * cm, 3.9 * cm, 4.5 * cm, 5.4 * cm])
cmp_table.setStyle(
    TableStyle(
        [
            # Header row
            ("BACKGROUND", (0, 0), (0, 0), colors.white),
            ("BACKGROUND", (1, 0), (1, 0), LEAF),
            ("BACKGROUND", (2, 0), (2, 0), TEAL),
            ("BACKGROUND", (3, 0), (3, 0), LAVENDER),
            ("TEXTCOLOR", (1, 0), (-1, 0), colors.white),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("FONTSIZE", (0, 0), (-1, 0), 12),
            ("ALIGN", (0, 0), (-1, 0), "CENTER"),
            # First column
            ("BACKGROUND", (0, 1), (0, -1), NAVY),
            ("TEXTCOLOR", (0, 1), (0, -1), colors.white),
            ("FONTNAME", (0, 1), (0, -1), "Helvetica-Bold"),
            # Body rows alternating tints
            ("BACKGROUND", (1, 1), (1, -1), SOFT_GREEN),
            ("BACKGROUND", (2, 1), (2, -1), SOFT_BLUE),
            ("BACKGROUND", (3, 1), (3, -1), SOFT_PURPLE),
            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
            ("LEFTPADDING", (0, 0), (-1, -1), 8),
            ("RIGHTPADDING", (0, 0), (-1, -1), 8),
            ("TOPPADDING", (0, 0), (-1, -1), 8),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
            ("INNERGRID", (0, 0), (-1, -1), 0.4, colors.white),
            ("BOX", (0, 0), (-1, -1), 0.8, NAVY),
        ]
    )
)
story.append(cmp_table)

story.append(PageBreak())

# ---------- Top mistakes ----------
story.append(section_banner("THE 11 BIGGEST MISTAKES (from the examiner reports)", bg=CORAL))
story.append(Spacer(1, 10))

mistakes = [
    "Ignoring the command word.",
    "Lifting from the resource without explaining it.",
    "Only using own knowledge — ignoring the resource.",
    "Defining a term instead of EXPLAINING how it works.",
    "Listing 3 shallow points instead of developing 1 deeply.",
    "Confusing similar ideas: saltation vs suspension; mass movement vs longshore drift; "
    "weathering vs erosion; characteristics vs formation conditions; data collection vs data presentation.",
    "Stating formation conditions when asked for characteristics (e.g. cyclones).",
    "Writing “advantage / disadvantage” answers that are mirrors of each other "
    "(“easy to do” / “hard to draw” — that's the same point).",
    "Forgetting the judgement at the end.",
    "Answering the WRONG fieldwork question (yes — this happens every year).",
    "Not naming a country / case study when the question asks for one.",
]

for i, m in enumerate(mistakes, start=1):
    num_para = Paragraph(f"<font color='white'><b>{i}</b></font>", ParagraphStyle("MNum", parent=BODY, fontSize=14, alignment=TA_CENTER, leading=18))
    txt_para = Paragraph(m, BODY)
    row = Table([[num_para, txt_para]], colWidths=[1.2 * cm, 16.2 * cm])
    bg = SOFT_PINK if i % 2 else SOFT_YELLOW
    row.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (0, 0), CORAL),
                ("BACKGROUND", (1, 0), (1, 0), bg),
                ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                ("LEFTPADDING", (0, 0), (-1, -1), 8),
                ("RIGHTPADDING", (0, 0), (-1, -1), 10),
                ("TOPPADDING", (0, 0), (-1, -1), 6),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
                ("BOX", (0, 0), (-1, -1), 0.4, CORAL),
            ]
        )
    )
    story.append(row)
    story.append(Spacer(1, 3))

story.append(PageBreak())

# ---------- Exam-day routine ----------
story.append(section_banner("YOUR EXAM-DAY ROUTINE", bg=TEAL))
story.append(Spacer(1, 10))

story.append(
    callout_box(
        "BEFORE YOU WRITE (60 seconds)",
        numbered(
            [
                "Underline the command word.",
                "Underline the topic and any limits (“physical factors”, “in a developing country”, etc.).",
                "Read the resource heading + axes / labels.",
                "Quickly jot 3 points (8-mark) or 4 points (12-mark) in the margin.",
                "Decide your judgement BEFORE you start writing.",
            ]
        ),
        bg=SOFT_YELLOW,
        border=SUNSHINE,
        title_color=CORAL,
    )
)

story.append(
    callout_box(
        "WHILE YOU WRITE",
        bullets(
            [
                "Open with a sentence that signals your structure (“Three main factors explain this…”).",
                "One paragraph per point.",
                "One piece of resource evidence per paragraph.",
                "One connective per paragraph: “because”, “this means”, “as a result”, “however”.",
            ]
        ),
        bg=SOFT_BLUE,
        border=NAVY,
        title_color=NAVY,
    )
)

story.append(
    callout_box(
        "AFTER YOU WRITE",
        bullets(
            [
                "Re-read the question.",
                "Did you answer THAT question (not a similar one)?",
                "Did you write a judgement?",
            ]
        ),
        bg=SOFT_GREEN,
        border=LEAF,
        title_color=LEAF,
    )
)

# How to use this guide
story.append(Spacer(1, 10))
story.append(section_banner("HOW TO USE THIS GUIDE", bg=LAVENDER))
story.append(Spacer(1, 10))

phases_data = [
    [
        "THIS WEEK",
        "<b>•</b> Read the structures so they feel familiar.<br/>"
        "<b>•</b> Pick one 6, one 8, and one 12 mark question from a past paper.<br/>"
        "<b>•</b> Write them out using the structures here. Time yourself.<br/>"
        "<b>•</b> Mark your own work using the checklists.",
    ],
    [
        "NEXT WEEK",
        "<b>•</b> Do the same — but try a different topic each time.<br/>"
        "<b>•</b> If you get stuck, look back at the worked example for that question type.",
    ],
    [
        "EXAM WEEK",
        "<b>•</b> Don't try to learn anything new. Just rehearse the structures.<br/>"
        "<b>•</b> Practise writing introductions and judgements — those are the easy marks most people miss.",
    ],
]
phases_rows = [
    [Paragraph(p[0], ParagraphStyle("Phase", parent=BODY, fontName="Helvetica-Bold", textColor=colors.white, fontSize=12, alignment=TA_CENTER)), Paragraph(p[1], BODY)]
    for p in phases_data
]
phases_table = Table(phases_rows, colWidths=[3.4 * cm, 14.0 * cm])
phases_table.setStyle(
    TableStyle(
        [
            ("BACKGROUND", (0, 0), (0, 0), LEAF),
            ("BACKGROUND", (0, 1), (0, 1), TEAL),
            ("BACKGROUND", (0, 2), (0, 2), CORAL),
            ("BACKGROUND", (1, 0), (1, 0), SOFT_GREEN),
            ("BACKGROUND", (1, 1), (1, 1), SOFT_BLUE),
            ("BACKGROUND", (1, 2), (1, 2), SOFT_PINK),
            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
            ("LEFTPADDING", (0, 0), (-1, -1), 10),
            ("RIGHTPADDING", (0, 0), (-1, -1), 10),
            ("TOPPADDING", (0, 0), (-1, -1), 10),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 10),
            ("BOX", (0, 0), (-1, -1), 0.6, NAVY),
            ("INNERGRID", (0, 0), (-1, -1), 0.3, colors.white),
        ]
    )
)
story.append(phases_table)

story.append(PageBreak())

# ---------- Final pep talk ----------
story.append(Spacer(1, 1.0 * cm))
story.append(section_banner("ONE LAST THING", bg=NAVY))
story.append(Spacer(1, 14))

story.append(
    Paragraph(
        "Examiners say the students who get top grades aren't the ones who know the most facts.",
        ParagraphStyle("Final", parent=BODY, fontSize=13, leading=18, alignment=TA_CENTER),
    )
)
story.append(Paragraph("They're the ones who:", ParagraphStyle("Final2", parent=BODY, fontSize=13, leading=18, alignment=TA_CENTER, spaceAfter=10)))

final_list = [
    ("Read the question carefully.", LEAF),
    ("Use the resource intelligently.", TEAL),
    ("Bring in their own knowledge.", LAVENDER),
    ("Finish with a clear judgement.", CORAL),
]
for text, col in final_list:
    p = Paragraph(
        f"<font color='white'><b>★ {text}</b></font>",
        ParagraphStyle("FinalItem", parent=BODY, fontSize=13, leading=16, alignment=TA_CENTER),
    )
    t = Table([[p]], colWidths=[14 * cm])
    t.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), col),
                ("LEFTPADDING", (0, 0), (-1, -1), 10),
                ("RIGHTPADDING", (0, 0), (-1, -1), 10),
                ("TOPPADDING", (0, 0), (-1, -1), 8),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
            ]
        )
    )
    t.hAlign = "CENTER"
    story.append(t)
    story.append(Spacer(1, 6))

story.append(Spacer(1, 12))
story.append(
    Paragraph(
        "You can do all four of those things. You don't need to be a genius — "
        "you need a structure and a bit of practice.",
        ParagraphStyle("Final3", parent=BODY, fontSize=12, leading=17, alignment=TA_CENTER),
    )
)
story.append(Spacer(1, 18))
story.append(
    Paragraph(
        "<b>You've got this. Good luck.</b>",
        ParagraphStyle(
            "FinalBig",
            parent=BODY,
            fontName="Helvetica-Bold",
            fontSize=24,
            leading=28,
            alignment=TA_CENTER,
            textColor=NAVY,
        ),
    )
)


# ---------- Build ----------
def build():
    doc = BaseDocTemplate(
        OUTPUT_PATH,
        pagesize=A4,
        leftMargin=1.6 * cm,
        rightMargin=1.6 * cm,
        topMargin=2.0 * cm,
        bottomMargin=1.6 * cm,
        title="iGCSE Geography Revision Guide",
        author="Revision Guide",
    )
    frame = Frame(
        doc.leftMargin,
        doc.bottomMargin,
        doc.width,
        doc.height,
        leftPadding=0,
        rightPadding=0,
        topPadding=0,
        bottomPadding=0,
        showBoundary=0,
    )
    template = PageTemplate(id="main", frames=[frame], onPage=header_footer)
    doc.addPageTemplates([template])
    doc.build(story)
    print(f"Wrote {OUTPUT_PATH}")


if __name__ == "__main__":
    build()
