"""Generate the English CV as a single-column, searchable PDF (requires ReportLab)."""

from pathlib import Path
from xml.sax.saxutils import escape

from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Paragraph, SimpleDocTemplate

OUTPUT = Path(__file__).resolve().parents[1] / "public" / "Violetta_Nicolaou_CV_EN_ATS.pdf"
EMAIL = "violettanicolaou@gmail.com"
PORTFOLIO = "https://violetta-cv.onrender.com/"
GITHUB = "https://github.com/ViolettaNcl"

NAME = "Violetta Nicolaou"
TITLE = "Full-Stack .NET Developer"
AVAILABILITY = "Open to fully remote roles and paid internships | Eligible to work in the EU without sponsorship"

STYLES = {
    "name": ParagraphStyle("Name", fontName="Helvetica-Bold", fontSize=23, leading=27, spaceAfter=2),
    "title": ParagraphStyle("Title", fontName="Helvetica-Bold", fontSize=12, leading=16, spaceAfter=3),
    "section": ParagraphStyle(
        "Section", fontName="Helvetica-Bold", fontSize=10.4, leading=13,
        spaceBefore=9, spaceAfter=3, keepWithNext=True,
    ),
    "role": ParagraphStyle(
        "Role", fontName="Helvetica-Bold", fontSize=9.8, leading=12.4,
        spaceBefore=4, spaceAfter=3, keepWithNext=True,
    ),
    "body": ParagraphStyle("Body", fontName="Helvetica", fontSize=9.65, leading=12.45, spaceAfter=3),
    "bullet": ParagraphStyle(
        "Bullet", fontName="Helvetica", fontSize=9.65, leading=12.45,
        leftIndent=11, bulletIndent=2, spaceAfter=3,
    ),
}


def link(url, label=None):
    return f'<link href="{escape(url)}" color="#23477B">{escape(label or url)}</link>'


def main():
    story = []

    def add(text, style="body"):
        story.append(Paragraph(text, STYLES[style], bulletText="•" if style == "bullet" else None))

    add(NAME, "name")
    add(TITLE, "title")
    add(f'{link("mailto:" + EMAIL, EMAIL)} | {link(GITHUB, "github.com/ViolettaNcl")} | '
        f'{link(PORTFOLIO, "violetta-cv.onrender.com")}')
    add(AVAILABILITY)

    add("Professional Summary", "section")
    add("Full-stack .NET developer with commercial freelance experience building and deploying web applications. "
        "Develops REST APIs with C#, ASP.NET Core, Entity Framework Core and SQL Server, and builds web interfaces "
        "with React and TypeScript. B2B SaaS integration support experience with Postman, SQL and application logs.")

    add("Technical Skills", "section")
    add("<b>Backend:</b> C#, .NET, ASP.NET Core, REST APIs, Entity Framework Core (EF Core), LINQ, SignalR, JWT")
    add("<b>Frontend:</b> JavaScript, TypeScript, React, Next.js, Blazor WebAssembly, HTML, CSS")
    add("<b>Data, testing and tools:</b> SQL Server, PostgreSQL, Docker, Git, GitHub Actions, CI/CD, "
        "xUnit, MSTest, Playwright, Postman, Swagger/OpenAPI")

    add("Professional Experience", "section")
    add("Full-Stack .NET Developer | Freelance | Mar 2025 - Present", "role")
    add("Deliver client projects from requirements and development through deployment and post-launch support.", "bullet")
    add("DentalClinic: built an ASP.NET Core booking API, patient portal and admin tools. Implemented JWT "
        "authentication, role-based access, SQL Server migrations and SignalR notifications.", "bullet")
    add("Containerised the platform with Docker, set up GitHub Actions CI and automated tests, "
        "and investigated issues after release.", "bullet")
    add(f'DentalClinic: {link("https://dental-clinic-vjux.onrender.com/", "Live application")} | '
        f'{link(GITHUB + "/DentalClinic", "GitHub repository")}')
    add("Luminol Academy: contribute to a commercial website for a psychology school in Blida using Next.js, "
        "React and TypeScript. Work includes programme and resource pages and multilingual layouts in English, "
        f'French and Arabic (RTL). {link("https://luminol-academy-web.vercel.app/en", "Public website")}', "bullet")

    add("Technical Support / Integration Support Specialist | AppXite | Dec 2025 - Oct 2026", "role")
    add("Supported B2B SaaS users in English and Russian through tickets, chat and email using Jira and Zendesk.", "bullet")
    add("Reproduced integration issues, tested REST APIs in Postman and used SQL and logs to isolate root causes. "
        "Worked with developers to verify fixes before release and documented solutions.", "bullet")

    add("Selected Projects", "section")
    add(f'<b>FleetManagement:</b> fleet dispatch and analytics PWA built with C#, .NET, Blazor WebAssembly and '
        f'ASP.NET Core. {link("https://violettancl.github.io/FleetManagement/app/", "Live demo")} | '
        f'{link(GITHUB + "/FleetManagement", "GitHub")}', "bullet")
    add(f'<b>Smart Route Planner:</b> route optimisation PWA with 132 automated tests covering unit, HTTP '
        f'integration and browser flows. {link(GITHUB + "/smart-route-planner", "GitHub")}', "bullet")
    add(f'<b>Bloom:</b> commercial Android app in beta, built with Kotlin, text-to-speech and right-to-left '
        f'localisation. {link("https://violettancl.github.io/bloom-beta/", "Public beta page")}', "bullet")

    add("Education", "section")
    add("<b>Vocational Diploma in Information Systems and Programming (with honours), 2026</b><br/>"
        "TOP Academy, Moscow International College of Digital Technologies")

    add("Languages", "section")
    add("Greek and Russian (native), English (C2), French (A2)")

    SimpleDocTemplate(
        str(OUTPUT), pagesize=A4, leftMargin=42, rightMargin=42, topMargin=36, bottomMargin=34,
        title=f"{NAME} | {TITLE}", author=NAME,
    ).build(story)


if __name__ == "__main__":
    main()
