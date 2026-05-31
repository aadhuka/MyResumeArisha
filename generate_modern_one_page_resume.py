from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.pdfgen import canvas
from reportlab.pdfbase.pdfmetrics import stringWidth


OUTPUT = "Arisha_Dhuka_Modern_AI_Aerospace_Resume.pdf"
W, H = letter

INK = colors.HexColor("#111827")
MUTED = colors.HexColor("#5b6678")
BLUE = colors.HexColor("#1f6feb")
NAVY = colors.HexColor("#14213d")
CYAN = colors.HexColor("#63d6ff")
CORAL = colors.HexColor("#ff6b5f")
GOLD = colors.HexColor("#d8a339")
PALE = colors.HexColor("#f4faff")
LINE = colors.HexColor("#d9e5f0")
WHITE = colors.white

LEFT = 0.42 * inch
RIGHT = W - 0.42 * inch
TOP = H - 0.38 * inch
BOTTOM = 0.38 * inch


def text(c, x, y, value, size=8, font="Helvetica", color=INK):
    c.setFillColor(color)
    c.setFont(font, size)
    c.drawString(x, y, value)


def centered(c, x, y, value, size=8, font="Helvetica", color=INK):
    c.setFillColor(color)
    c.setFont(font, size)
    c.drawCentredString(x, y, value)


def wrap_lines(value, font, size, max_width):
    words = value.replace("\n", " \n ").split()
    lines = []
    current = ""
    for word in words:
        if word == "\n":
            if current:
                lines.append(current)
                current = ""
            continue
        candidate = word if not current else f"{current} {word}"
        if stringWidth(candidate, font, size) <= max_width:
            current = candidate
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def paragraph(c, x, y, value, width, size=7.35, leading=9.4, font="Helvetica", color=INK):
    c.setFillColor(color)
    c.setFont(font, size)
    for line in wrap_lines(value, font, size, width):
        c.drawString(x, y, line)
        y -= leading
    return y


def section(c, x, y, title, width):
    c.setStrokeColor(LINE)
    c.setLineWidth(0.75)
    c.line(x, y - 4, x + width, y - 4)
    text(c, x, y + 2, title.upper(), 8.6, "Helvetica-Bold", NAVY)
    return y - 17


def pill(c, x, y, label, fill=PALE, stroke=LINE):
    font = "Helvetica-Bold"
    size = 6.65
    pad_x = 6
    w = stringWidth(label, font, size) + pad_x * 2
    c.setFillColor(fill)
    c.setStrokeColor(stroke)
    c.roundRect(x, y - 9, w, 14, 5, fill=1, stroke=1)
    text(c, x + pad_x, y - 5.1, label, size, font, NAVY)
    return x + w + 4


def bullet(c, x, y, value, width, color=INK):
    c.setFillColor(BLUE)
    c.circle(x + 2, y + 2, 1.45, fill=1, stroke=0)
    return paragraph(c, x + 9, y, value, width - 9, 7.1, 9.0, "Helvetica", color) - 1


def project_card(c, x, y, w, title, tag, body, accent):
    h = 76
    c.setFillColor(WHITE)
    c.setStrokeColor(LINE)
    c.roundRect(x, y - h, w, h, 6, fill=1, stroke=1)
    c.setFillColor(accent)
    c.roundRect(x, y - h, 5, h, 5, fill=1, stroke=0)
    text(c, x + 12, y - 17, title, 8.2, "Helvetica-Bold", INK)
    text(c, x + 12, y - 29, tag, 6.8, "Helvetica-Bold", BLUE)
    paragraph(c, x + 12, y - 41, body, w - 24, 6.7, 8.3, "Helvetica", MUTED)
    return y - h - 8


def draw_background(c):
    c.setFillColor(colors.HexColor("#fbfdff"))
    c.rect(0, 0, W, H, fill=1, stroke=0)

    c.setFillColor(PALE)
    c.roundRect(LEFT, H - 1.95 * inch, RIGHT - LEFT, 1.55 * inch, 14, fill=1, stroke=0)
    c.setFillColor(colors.Color(0.12, 0.44, 0.92, alpha=0.08))
    c.circle(W - 1.25 * inch, H - 0.98 * inch, 0.72 * inch, fill=1, stroke=0)
    c.setFillColor(colors.Color(1.0, 0.42, 0.37, alpha=0.09))
    c.circle(W - 2.28 * inch, H - 1.42 * inch, 0.45 * inch, fill=1, stroke=0)

    c.setStrokeColor(colors.Color(0.12, 0.44, 0.92, alpha=0.28))
    c.setLineWidth(0.8)
    c.arc(W - 2.7 * inch, H - 1.85 * inch, W - 0.18 * inch, H - 0.18 * inch, 190, 115)
    c.arc(W - 2.18 * inch, H - 1.72 * inch, W - 0.02 * inch, H - 0.28 * inch, 188, 112)
    c.setFillColor(CORAL)
    c.circle(W - 0.86 * inch, H - 0.66 * inch, 3.2, fill=1, stroke=0)
    c.setFillColor(GOLD)
    c.circle(W - 1.28 * inch, H - 1.02 * inch, 2.5, fill=1, stroke=0)

    c.setFillColor(NAVY)
    c.roundRect(LEFT + 0.02 * inch, H - 1.18 * inch, 0.46 * inch, 0.46 * inch, 7, fill=1, stroke=0)
    centered(c, LEFT + 0.25 * inch, H - 1.03 * inch, "AD", 10, "Helvetica-Bold", WHITE)


def draw_header(c):
    name_x = LEFT + 0.68 * inch
    text(c, name_x, H - 0.82 * inch, "Arisha Dhuka", 28, "Helvetica-Bold", INK)
    text(c, name_x, H - 1.05 * inch, "AI + AEROSPACE ENGINEERING | SPACECRAFT DESIGN | COMPUTATIONAL SYSTEMS", 7.8, "Helvetica-Bold", BLUE)
    paragraph(
        c,
        name_x,
        H - 1.28 * inch,
        "Aerospace engineering student focused on design, problem-solving, astronautics, and applied AI. "
        "Interested in spacecraft systems, mission design, robotics, and intelligent engineering tools.",
        4.38 * inch,
        7.6,
        9.5,
        "Helvetica",
        MUTED,
    )

    contact_y = H - 1.73 * inch
    contact = [
        ("Phone", "(512) 745-3918", None),
        ("Email", "aadhuka@googlemail.com", "mailto:aadhuka@googlemail.com"),
        ("LinkedIn", "linkedin.com/in/arisha-dhuka-4ba356335", "https://www.linkedin.com/in/arisha-dhuka-4ba356335/"),
    ]
    x = LEFT + 0.12 * inch
    for label, value, link in contact:
        text(c, x, contact_y, label.upper(), 5.7, "Helvetica-Bold", BLUE)
        text(c, x, contact_y - 10, value, 6.8, "Helvetica-Bold", INK)
        tw = stringWidth(value, "Helvetica-Bold", 6.8)
        if link:
            c.linkURL(link, (x, contact_y - 12, x + tw, contact_y), relative=0)
        x += 2.05 * inch


def build():
    c = canvas.Canvas(OUTPUT, pagesize=letter)
    c.setTitle("Arisha Dhuka - Modern AI Aerospace Resume")
    draw_background(c)
    draw_header(c)

    col_gap = 0.18 * inch
    left_w = 3.58 * inch
    right_w = RIGHT - (LEFT + left_w + col_gap)
    lx = LEFT
    rx = LEFT + left_w + col_gap
    y_left = H - 2.2 * inch
    y_right = H - 2.2 * inch

    y_left = section(c, lx, y_left, "Education", left_w)
    text(c, lx, y_left, "Embry-Riddle Aeronautical University", 8.6, "Helvetica-Bold", INK)
    text(c, lx, y_left - 11, "B.S. Aerospace Engineering | May 2027 | GPA 3.32/4.0", 7.2, "Helvetica-Bold", BLUE)
    paragraph(c, lx, y_left - 24, "Concentration: Astronautics, Spacecraft Design. Minors: Computational Mathematics & Computer Science.", left_w, 7.0, 8.8, "Helvetica", MUTED)
    y_left -= 56

    y_left = section(c, lx, y_left, "AI + Engineering Skills", left_w)
    x = lx
    for label in ["OpenAI API", "LLMs", "RAG", "Python", "Java"]:
        x = pill(c, x, y_left, label)
    x = lx
    y_left -= 18
    for label in ["MATLAB", "CATIA v.5", "NASTRAN", "Drafting", "Research"]:
        x = pill(c, x, y_left, label)
    x = lx
    y_left -= 18
    for label in ["Excel", "PowerPoint", "Teams", "Urdu Fluent", "French Basic"]:
        x = pill(c, x, y_left, label)
    y_left -= 28

    y_left = section(c, lx, y_left, "Experience", left_w)
    text(c, lx, y_left, "AI Intern - Alium Technology, Inc.", 8.5, "Helvetica-Bold", INK)
    text(c, lx, y_left - 11, "Daytona Beach, FL | June 2025 - Aug. 2025", 6.9, "Helvetica-Bold", BLUE)
    y_left = bullet(c, lx, y_left - 25, "Learned AI application development using LLMs, RAG, and the OpenAI API.", left_w)
    y_left = bullet(c, lx, y_left, "Reviewed AI/LLM code supporting knowledge-base search and information retrieval.", left_w)
    y_left -= 8

    y_left = section(c, lx, y_left, "Leadership", left_w)
    leadership = [
        "Treasurer, Society of Women Engineers - April 2026 - Present",
        "SWE Fundraising Committee - Spring 2024 - Present",
        "Community Engagement Chair, Theta Phi Alpha - Fall 2025 - Present",
        "IEEE AM-Bot Founding Member - Spring 2025",
        "AIAA Member - Fall 2024 - Present",
    ]
    for item in leadership:
        y_left = bullet(c, lx, y_left, item, left_w)

    y_right = section(c, rx, y_right, "Signature Projects", right_w)
    y_right = project_card(
        c,
        rx,
        y_right + 4,
        right_w,
        "Mars Research Mission - AIAA SDC",
        "Guidance, navigation, control + systems reporting",
        "Developed a Mars research mission with payload and transportation constraints. Led GNC research before collaborating with systems engineers and the team lead on the final report.",
        BLUE,
    )
    y_right = project_card(
        c,
        rx,
        y_right,
        right_w,
        "Launch Vehicle with Payload",
        "Project lead | 3-person team",
        "Created milestones, delegated work, and led final paper/presentation development for a launch vehicle designed around a predetermined payload and orbit.",
        CORAL,
    )
    y_right = project_card(
        c,
        rx,
        y_right,
        right_w,
        "Aerodynamics Lab - Winglet Study",
        "Wind tunnel testing + MATLAB data refinement",
        "Built and tested wing versions with and without winglets in the ERAU wind tunnel. Processed data in MATLAB to compare aerodynamic efficiency.",
        GOLD,
    )
    y_right = project_card(
        c,
        rx,
        y_right,
        right_w,
        "IEEE AM-Bot + CATIA Skateboard",
        "Robotics planning + parametric CAD modeling",
        "Helped define a two-year welcome robot roadmap. Modeled a skateboard in CATIA and improved the design for learners with balance issues.",
        CYAN,
    )

    y_right = section(c, rx, y_right + 1, "Software Projects", right_w)
    link_y = y_right
    text(c, rx, link_y, "CS455", 8.4, "Helvetica-Bold", INK)
    text(c, rx + 0.48 * inch, link_y, "github.com/Sleepwalker423/CS455", 7.0, "Helvetica-Bold", BLUE)
    c.linkURL("https://github.com/Sleepwalker423/CS455.git", (rx + 0.48 * inch, link_y - 2, rx + 2.55 * inch, link_y + 9), relative=0)
    text(c, rx, link_y - 15, "SanePlan", 8.4, "Helvetica-Bold", INK)
    text(c, rx + 0.68 * inch, link_y - 15, "github.com/AleDenshi/SanePlan", 7.0, "Helvetica-Bold", BLUE)
    c.linkURL("https://github.com/AleDenshi/SanePlan.git", (rx + 0.68 * inch, link_y - 17, rx + 2.75 * inch, link_y - 6), relative=0)

    c.setStrokeColor(colors.Color(0.12, 0.44, 0.92, alpha=0.22))
    c.setLineWidth(0.7)
    c.line(LEFT, BOTTOM + 0.12 * inch, RIGHT, BOTTOM + 0.12 * inch)
    centered(c, W / 2, BOTTOM - 0.03 * inch, "Built for aerospace, AI, mission design, and engineering internship opportunities", 7.0, "Helvetica-Bold", MUTED)

    c.showPage()
    c.save()


if __name__ == "__main__":
    build()
