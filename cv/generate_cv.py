#!/usr/bin/env python3
"""Generate an ATS-friendly PDF CV for Ufukcan Sercemeli.

ATS-friendly choices: single column, real selectable text, no tables,
no graphics, standard section headings, embedded Unicode font so
Turkish characters extract correctly.

Usage: python3 generate_cv.py [output.pdf]
"""

import sys

from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
pdfmetrics.registerFont(TTFont("Body", f"{FONT_DIR}/DejaVuSans.ttf"))
pdfmetrics.registerFont(TTFont("Bold", f"{FONT_DIR}/DejaVuSans-Bold.ttf"))

PAGE_W, PAGE_H = A4
MARGIN = 15 * mm
CONTENT_W = PAGE_W - 2 * MARGIN


def wrap(text, font, size, width):
    words = text.split()
    lines, line = [], ""
    for word in words:
        candidate = f"{line} {word}".strip()
        if pdfmetrics.stringWidth(candidate, font, size) <= width:
            line = candidate
        else:
            if line:
                lines.append(line)
            line = word
    if line:
        lines.append(line)
    return lines


class CV:
    def __init__(self, path):
        from reportlab.pdfgen import canvas

        self.c = canvas.Canvas(path, pagesize=A4)
        self.y = PAGE_H - MARGIN

    def _ensure(self, needed):
        if self.y - needed < MARGIN:
            self.c.showPage()
            self.y = PAGE_H - MARGIN

    def text(self, s, font="Body", size=9.5, leading=None, indent=0, space_after=0):
        leading = leading or size * 1.28
        avail = CONTENT_W - indent
        for line in wrap(s, font, size, avail):
            self._ensure(leading)
            self.c.setFont(font, size)
            self.c.drawString(MARGIN + indent, self.y - size, line)
            self.y -= leading
        self.y -= space_after

    def bullet(self, s, size=9.5):
        leading = size * 1.28
        avail = CONTENT_W - 5 * mm
        lines = wrap(s, "Body", size, avail)
        for i, line in enumerate(lines):
            self._ensure(leading)
            self.c.setFont("Body", size)
            if i == 0:
                self.c.drawString(MARGIN, self.y - size, "-")
            self.c.drawString(MARGIN + 5 * mm, self.y - size, line)
            self.y -= leading

    def heading(self, s):
        self._ensure(10 * mm)
        self.y -= 2.2 * mm
        self.c.setFont("Bold", 11)
        self.c.drawString(MARGIN, self.y - 11, s.upper())
        self.y -= 11 * 1.2
        self.c.setLineWidth(0.6)
        self.c.line(MARGIN, self.y, PAGE_W - MARGIN, self.y)
        self.y -= 2 * mm

    def entry_header(self, title, dates):
        date_w = pdfmetrics.stringWidth(dates, "Body", 9.5) + 4 * mm if dates else 0
        lines = wrap(title, "Bold", 10, CONTENT_W - date_w)
        for i, line in enumerate(lines):
            self._ensure(6 * mm)
            self.c.setFont("Bold", 10)
            self.c.drawString(MARGIN, self.y - 10, line)
            if i == 0 and dates:
                self.c.setFont("Body", 9.5)
                self.c.drawRightString(PAGE_W - MARGIN, self.y - 10, dates)
            self.y -= 10 * 1.4

    def gap(self, h=2):
        self.y -= h * mm

    def save(self):
        self.c.save()


def main(out="Ufukcan_Sercemeli_CV.pdf"):
    cv = CV(out)

    # Header
    cv.c.setFont("Bold", 19)
    cv.c.drawString(MARGIN, cv.y - 19, "UFUKCAN SERÇEMELİ")
    cv.y -= 19 * 1.35
    cv.text("IT Administrator | AI Workflows & Automation Developer",
            font="Bold", size=10.5, space_after=1.5 * mm)
    cv.text("Ankara, Türkiye | sercemelufuk@gmail.com | "
            "linkedin.com/in/sercemelufuk | github.com/ufuksercemeli | "
            "sercemelufuk.com", size=9)

    cv.heading("Summary")
    cv.text("IT professional who started with web design and evolved into software "
            "development and IT operations, combining user-focused thinking with "
            "strong technical depth. Currently focused on AI, automation, and "
            "LLM-powered systems. Experienced in system administration, technical "
            "support, backend development, and infrastructure monitoring. Open to "
            "remote roles in product-driven, curious teams.")

    cv.heading("Work Experience")

    cv.entry_header("Information Technology Administrator — Uğur Schools",
                    "Mar 2023 – Aug 2025")
    cv.bullet("Managed IT operations, technical support, and information systems "
              "across multiple campus environments.")
    cv.bullet("Maintained IT infrastructure, performed troubleshooting and system "
              "administration for daily operations of an educational organization.")
    cv.bullet("Supported end users and resolved hardware, software, and network "
              "issues to keep classroom and administrative systems running.")
    cv.gap()

    cv.entry_header("Game Tester (Freelance) — Keep Games", "Mar 2023 – Jun 2023")
    cv.bullet("Performed game testing and beta testing, identifying bugs, gameplay "
              "issues, and usability problems.")
    cv.bullet("Delivered detailed feedback and reports that improved game quality, "
              "stability, and player experience.")
    cv.gap()

    cv.entry_header("Web Developer Intern — Picus Security", "Oct 2021 – Jan 2022")
    cv.bullet("Contributed to backend development and web engineering tasks using "
              "Python, Golang, and PHP.")
    cv.bullet("Gained hands-on experience building secure, scalable web applications "
              "within professional development workflows.")
    cv.gap()

    cv.entry_header("Web Designer Intern — Altınbaş University", "Jun 2021 – Aug 2021")
    cv.bullet("Managed websites with WordPress; handled content creation, editing, "
              "and site structure management (CMS principles).")
    cv.bullet("Designed responsive, user-friendly pages with Elementor.")

    cv.heading("Education")
    cv.entry_header("Associate's Degree, Computer Science — "
                    "Sakarya University of Applied Sciences",
                    "Sep 2020 – Jun 2022")
    cv.bullet("GPA: 3.08 / 4.00. Strong foundation in core computer science "
              "principles, software development, and practical IT skills.")

    cv.heading("Projects")
    cv.entry_header("Montito — Infrastructure Monitoring Platform (Open Source)", "")
    cv.bullet("On-prem infrastructure monitoring platform for enterprise IT teams, "
              "built with Go (Fiber API), Vue, and a Docker-first server architecture.")
    cv.bullet("Combines lightweight native agents and secure SNMP v3 polling to "
              "deliver system inventory, real-time metrics, and observability-style "
              "dashboards; designed for scalability, security, and air-gapped "
              "environments.")
    cv.gap()
    cv.entry_header("Personal Portfolio Website — sercemelufuk.com", "")
    cv.bullet("Designed and built a personal portfolio site with a focus on "
              "simplicity, performance, and full control over the stack.")

    cv.heading("Skills")
    cv.text("Programming: Python, Go (Golang), PHP, JavaScript, Lua, PowerShell, "
            "HTML5, CSS3")
    cv.text("AI / Machine Learning: PyTorch, TensorFlow, NumPy, LLM-powered "
            "workflows, generative AI, automation")
    cv.text("Databases: MySQL, MongoDB")
    cv.text("Infrastructure & Tools: Docker, Git, Linux, Raspberry Pi, Pi-hole, "
            "Home Assistant, SNMP")
    cv.text("Web & Design: WordPress, Elementor, Vue, Figma, responsive design")
    cv.text("IT Operations: System administration, technical support, "
            "troubleshooting, network and infrastructure maintenance")
    cv.text("Languages: Turkish (Native), English (Professional)")

    cv.save()
    print(f"Wrote {out}")


if __name__ == "__main__":
    main(*sys.argv[1:2])
