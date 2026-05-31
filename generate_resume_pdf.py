from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    BaseDocTemplate,
    Frame,
    FrameBreak,
    PageBreak,
    PageTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
)


OUTPUT = "Arisha_Dhuka_Resume.pdf"

PAGE_W, PAGE_H = letter
MARGIN = 0.42 * inch
SIDEBAR_W = 1.86 * inch
GUTTER = 0.24 * inch
MAIN_X = MARGIN + SIDEBAR_W + GUTTER
MAIN_W = PAGE_W - MAIN_X - MARGIN
CONTENT_TOP = PAGE_H - 1.55 * inch

INK = colors.HexColor("#172033")
MUTED = colors.HexColor("#5d6a80")
BLUE = colors.HexColor("#2f80ed")
NAVY = colors.HexColor("#19376d")
SKY = colors.HexColor("#eef8ff")
LINE = colors.HexColor("#d9e2ec")
CORAL = colors.HexColor("#ff7b6e")
GOLD = colors.HexColor("#d8a339")
WHITE = colors.white


styles = {
    "name": ParagraphStyle(
        "name",
        fontName="Helvetica-Bold",
        fontSize=31,
        leading=30,
        textColor=INK,
        spaceAfter=4,
    ),
    "title": ParagraphStyle(
        "title",
        fontName="Helvetica-Bold",
        fontSize=9.2,
        leading=12,
        textColor=BLUE,
        uppercase=True,
        spaceAfter=6,
    ),
    "body": ParagraphStyle(
        "body",
        fontName="Helvetica",
        fontSize=8.15,
        leading=11.2,
        textColor=INK,
        alignment=TA_LEFT,
    ),
    "small": ParagraphStyle(
        "small",
        fontName="Helvetica",
        fontSize=7.35,
        leading=9.4,
        textColor=MUTED,
    ),
    "small_bold": ParagraphStyle(
        "small_bold",
        fontName="Helvetica-Bold",
        fontSize=7.35,
        leading=9.4,
        textColor=INK,
    ),
    "section": ParagraphStyle(
        "section",
        fontName="Helvetica-Bold",
        fontSize=10,
        leading=12,
        textColor=NAVY,
        spaceBefore=5,
        spaceAfter=6,
    ),
    "role": ParagraphStyle(
        "role",
        fontName="Helvetica-Bold",
        fontSize=8.45,
        leading=10.6,
        textColor=INK,
        spaceAfter=1,
    ),
    "meta": ParagraphStyle(
        "meta",
        fontName="Helvetica-Bold",
        fontSize=7.4,
        leading=9.4,
        textColor=BLUE,
        spaceAfter=2,
    ),
    "link": ParagraphStyle(
        "link",
        fontName="Helvetica-Bold",
        fontSize=7.6,
        leading=9.5,
        textColor=BLUE,
    ),
}


def p(text, style="body"):
    return Paragraph(text, styles[style])


def bullet(text):
    return Paragraph(f"&bull; {text}", styles["body"])


def section(title):
    return p(title.upper(), "section")


def project(title, meta, body):
    return [
        p(title, "role"),
        p(meta, "meta"),
        p(body, "body"),
        Spacer(1, 0.08 * inch),
    ]


def draw_header(canvas, doc):
    canvas.saveState()

    canvas.setFillColor(SKY)
    canvas.rect(0, PAGE_H - 1.28 * inch, PAGE_W, 1.28 * inch, fill=1, stroke=0)
    canvas.setStrokeColor(colors.Color(0.18, 0.50, 0.93, alpha=0.22))
    canvas.setLineWidth(0.8)
    canvas.arc(PAGE_W - 2.35 * inch, PAGE_H - 1.12 * inch, PAGE_W + 0.2 * inch, PAGE_H + 0.7 * inch, 190, 115)
    canvas.arc(PAGE_W - 1.55 * inch, PAGE_H - 0.95 * inch, PAGE_W + 0.55 * inch, PAGE_H + 0.65 * inch, 185, 110)
    canvas.setFillColor(CORAL)
    canvas.circle(PAGE_W - 1.16 * inch, PAGE_H - 0.42 * inch, 3.2, fill=1, stroke=0)
    canvas.setFillColor(GOLD)
    canvas.circle(PAGE_W - 0.72 * inch, PAGE_H - 0.68 * inch, 2.4, fill=1, stroke=0)

    canvas.setFillColor(NAVY)
    canvas.roundRect(MARGIN, PAGE_H - 0.95 * inch, 0.45 * inch, 0.45 * inch, 5, fill=1, stroke=0)
    canvas.setFillColor(WHITE)
    canvas.setFont("Helvetica-Bold", 10)
    canvas.drawCentredString(MARGIN + 0.225 * inch, PAGE_H - 0.79 * inch, "AD")

    canvas.setFont("Helvetica-Bold", 30)
    canvas.setFillColor(INK)
    canvas.drawString(MAIN_X, PAGE_H - 0.63 * inch, "Arisha Dhuka")
    canvas.setFont("Helvetica-Bold", 8.5)
    canvas.setFillColor(BLUE)
    canvas.drawString(MAIN_X, PAGE_H - 0.86 * inch, "AEROSPACE ENGINEERING | ASTRONAUTICS | SPACECRAFT DESIGN")

    contact = "(512) 745-3918   |   aadhuka@googlemail.com   |   linkedin.com/in/arisha-dhuka-4ba356335"
    canvas.setFont("Helvetica", 7.6)
    canvas.setFillColor(MUTED)
    canvas.drawString(MAIN_X, PAGE_H - 1.08 * inch, contact)

    canvas.setFillColor(NAVY)
    canvas.rect(0, 0, MARGIN + SIDEBAR_W, PAGE_H - 1.28 * inch, fill=1, stroke=0)
    canvas.setFillColor(colors.Color(1, 1, 1, alpha=0.06))
    canvas.circle(0.54 * inch, 4.85 * inch, 1.15 * inch, fill=1, stroke=0)
    canvas.circle(1.28 * inch, 2.25 * inch, 0.82 * inch, fill=1, stroke=0)

    canvas.setStrokeColor(LINE)
    canvas.setLineWidth(0.7)
    canvas.line(MAIN_X, PAGE_H - 1.33 * inch, PAGE_W - MARGIN, PAGE_H - 1.33 * inch)

    canvas.restoreState()


def sidebar_flowables():
    return [
        p("<font color='white'><b>EDUCATION</b></font>", "small_bold"),
        Spacer(1, 0.07 * inch),
        p("<font color='white'><b>Embry-Riddle Aeronautical University</b></font>", "small_bold"),
        p("<font color='#d9e8ff'>B.S. Aerospace Engineering<br/>May 2027<br/>GPA: 3.32 / 4.0</font>", "small"),
        Spacer(1, 0.12 * inch),
        p("<font color='#d9e8ff'>Concentration: Astronautics, Spacecraft Design</font>", "small"),
        p("<font color='#d9e8ff'>Minors: Computational Mathematics &amp; Computer Science</font>", "small"),
        Spacer(1, 0.22 * inch),
        p("<font color='white'><b>ENGINEERING</b></font>", "small_bold"),
        Spacer(1, 0.07 * inch),
        p("<font color='#d9e8ff'>NASTRAN<br/>CATIA v.5<br/>MATLAB<br/>Drafting<br/>Research</font>", "small"),
        Spacer(1, 0.22 * inch),
        p("<font color='white'><b>PROGRAMMING</b></font>", "small_bold"),
        Spacer(1, 0.07 * inch),
        p("<font color='#d9e8ff'>Python<br/>Java<br/>LLMs<br/>RAG workflows<br/>OpenAI API exposure</font>", "small"),
        Spacer(1, 0.22 * inch),
        p("<font color='white'><b>TOOLS</b></font>", "small_bold"),
        Spacer(1, 0.07 * inch),
        p("<font color='#d9e8ff'>Microsoft Word<br/>Excel<br/>PowerPoint<br/>Teams</font>", "small"),
        Spacer(1, 0.22 * inch),
        p("<font color='white'><b>LANGUAGES</b></font>", "small_bold"),
        Spacer(1, 0.07 * inch),
        p("<font color='#d9e8ff'>Urdu: Fluent<br/>French: Basic</font>", "small"),
    ]


def main_flowables():
    flow = []
    flow.append(section("Profile"))
    flow.append(
        p(
            "Aerospace engineering student with a passion for design and problem-solving. "
            "Eager to apply spacecraft design, computational, and AI knowledge in professional "
            "settings to contribute to cutting-edge projects and gain industry experience."
        )
    )
    flow.append(Spacer(1, 0.09 * inch))

    flow.append(section("Work Experience"))
    flow.extend(
        project(
            "AI Intern - Alium Technology, Inc.",
            "Daytona Beach, FL | June 2025 - Aug. 2025",
            "Learned the software development process for AI applications using LLMs, RAG "
            "(Retrieval-Augmented Generation), and the OpenAI API. Reviewed and analyzed AI/LLM "
            "code using RAG for knowledge base search and information retrieval.",
        )
    )

    flow.append(section("Project Experience"))
    flow.extend(
        project(
            "AIAA SDC Project - Mars Research Mission",
            "Member of 10-person team",
            "Developed a Mars research mission including payload and transportation within AIAA "
            "requirements and constraints. Led guidance, navigation, and control research before "
            "transitioning into team report writing with sub-project systems engineers and team lead.",
        )
    )
    flow.extend(
        project(
            "Aerodynamics Lab - Winglet Efficiency Study",
            "Member of 5-person team",
            "Designed two wing versions, with and without winglets, for ERAU Lehman wind tunnel "
            "testing. Processed and refined wind tunnel data in MATLAB to compare aerodynamic "
            "efficiency and reported findings in a formal technical document.",
        )
    )
    flow.extend(
        project(
            "Launch Vehicle Project - Rocket with Payload",
            "Project Lead of 3-person team",
            "Formulated milestones and delegated work to design a launch vehicle for a predetermined "
            "payload and orbit. Led paper and presentation development while motivating teammates "
            "to complete technical requirements.",
        )
    )
    flow.append(PageBreak())
    return flow


def page_two_flowables():
    flow = []
    flow.append(section("Additional Projects"))
    flow.extend(
        project(
            "IEEE AM-Bot Project - Pre-Planning and Design",
            "Founding member, 5-person team",
            "Started a group project to create an ERAU welcome robot under IEEE. Built an early "
            "plan with a rough timeline and hardware/software goals for the next two years.",
        )
    )
    flow.extend(
        project(
            "CATIA Class Project - Model Skateboard",
            "Individual project",
            "Dimensioned a skateboard with calipers and modeled it using CATIA Part, Assembly, "
            "Generative Shape, and Parametric Design Workbenches. Improved accessibility for learners "
            "with balance issues and used Drafting and Real Time Rendering Workbenches.",
        )
    )

    flow.append(section("Selected Software Projects"))
    flow.append(
        Table(
            [
                [
                    p("<b>CS455</b><br/><font color='#5d6a80'>Computer science project work and technical implementation.</font>", "body"),
                    p("<link href='https://github.com/Sleepwalker423/CS455.git'>github.com/Sleepwalker423/CS455</link>", "link"),
                ],
                [
                    p("<b>SanePlan</b><br/><font color='#5d6a80'>Planning-focused software project with application development practice.</font>", "body"),
                    p("<link href='https://github.com/AleDenshi/SanePlan.git'>github.com/AleDenshi/SanePlan</link>", "link"),
                ],
            ],
            colWidths=[2.15 * inch, 2.35 * inch],
            style=TableStyle(
                [
                    ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#f5fbff")),
                    ("BOX", (0, 0), (-1, -1), 0.7, LINE),
                    ("INNERGRID", (0, 0), (-1, -1), 0.45, LINE),
                    ("VALIGN", (0, 0), (-1, -1), "TOP"),
                    ("LEFTPADDING", (0, 0), (-1, -1), 8),
                    ("RIGHTPADDING", (0, 0), (-1, -1), 8),
                    ("TOPPADDING", (0, 0), (-1, -1), 7),
                    ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
                ]
            ),
        )
    )
    flow.append(Spacer(1, 0.11 * inch))

    flow.append(section("Leadership"))
    leadership = [
        "Treasurer, Society of Women Engineers, ERAU Chapter - April 2026 - Present",
        "Fundraising Committee, Society of Women Engineers, ERAU Chapter - Spring 2024 - Present",
        "Community Engagement Chair, Theta Phi Alpha - Fall 2025 - Present",
        "Member, IEEE, AM-Bot Project Founding Member - Spring 2025",
        "Member, AIAA - Fall 2024 - Present",
        "Member, AIAA-SDC, ERAU Chapter - Fall 2024 - Spring 2025",
    ]
    for item in leadership:
        flow.append(bullet(item))
    return flow


def build_pdf():
    doc = BaseDocTemplate(
        OUTPUT,
        pagesize=letter,
        leftMargin=MARGIN,
        rightMargin=MARGIN,
        topMargin=1.55 * inch,
        bottomMargin=0.42 * inch,
    )

    sidebar = Frame(MARGIN, 0.48 * inch, SIDEBAR_W - 0.16 * inch, PAGE_H - 1.92 * inch, showBoundary=0)
    main = Frame(MAIN_X, 0.48 * inch, MAIN_W, PAGE_H - 1.92 * inch, showBoundary=0)
    template = PageTemplate(id="resume", frames=[sidebar, main], onPage=draw_header)
    doc.addPageTemplates([template])

    story = sidebar_flowables() + [FrameBreak] + main_flowables()
    story += sidebar_flowables() + [FrameBreak] + page_two_flowables()
    doc.build(story)


if __name__ == "__main__":
    build_pdf()
