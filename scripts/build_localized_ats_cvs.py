"""Generate Russian and Greek ATS PDFs using ReportLab and DejaVu Sans."""

import argparse
from pathlib import Path

from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph, SimpleDocTemplate

from build_ats_cv import EMAIL, GITHUB, OUTPUT, PORTFOLIO, STYLES, link

RU = [
    ("name", "Виолетта Николау"),
    ("title", "Full-Stack .NET разработчик"),
    ("availability", "Полностью удалённые вакансии и оплачиваемые стажировки | Право на работу в ЕС без визового спонсорства"),
    ("section", "Профессиональный профиль"),
    ("body", "Разрабатываю и запускаю коммерческие веб-приложения. Создаю REST API на C#, ASP.NET Core, "
     "Entity Framework Core и SQL Server, а веб-интерфейсы — на React и TypeScript. "
     "Поддерживала интеграции B2B SaaS с помощью Postman, SQL и логов приложения."),
    ("section", "Технические навыки"),
    ("body", "<b>Серверная разработка:</b> C#, .NET, ASP.NET Core, REST API, Entity Framework Core (EF Core), LINQ, SignalR, JWT"),
    ("body", "<b>Веб-интерфейсы:</b> JavaScript, TypeScript, React, Next.js, Blazor WebAssembly, HTML, CSS"),
    ("body", "<b>Данные, тестирование и инструменты:</b> SQL Server, PostgreSQL, Docker, Git, GitHub Actions, "
     "CI/CD, xUnit, MSTest, Playwright, Postman, Swagger/OpenAPI"),
    ("section", "Опыт работы"),
    ("role", "Full-Stack .NET разработчик | Фриланс | Март 2025 — настоящее время"),
    ("bullet", "Веду клиентские проекты от сбора требований и разработки до развёртывания и сопровождения."),
    ("bullet", "DentalClinic: разработала API записи на приём на ASP.NET Core, кабинет пациента и инструменты "
     "администратора. Реализовала JWT-аутентификацию, ролевой доступ, миграции SQL Server и уведомления SignalR."),
    ("bullet", "Подготовила Docker-контейнеры, настроила CI в GitHub Actions и автотесты. Диагностировала ошибки после релиза."),
    ("body", f'DentalClinic: {link("https://dental-clinic-vjux.onrender.com/", "Приложение")} | {link(GITHUB + "/DentalClinic", "Репозиторий GitHub")}'),
    ("bullet", "Luminol Academy: участвую в разработке коммерческого сайта школы психологии в Блиде на Next.js, "
     "React и TypeScript. Работаю над страницами программ, библиотекой материалов и интерфейсами на английском, "
     f'французском и арабском (RTL). {link("https://luminol-academy-web.vercel.app/en", "Сайт академии")}'),
    ("role", "Специалист технической поддержки и интеграций | AppXite | Дек. 2025 — окт. 2026"),
    ("bullet", "Поддерживала пользователей B2B SaaS на английском и русском через тикеты, чат и почту в Jira и Zendesk."),
    ("bullet", "Воспроизводила проблемы интеграций, проверяла REST API в Postman, искала причины по логам и SQL. "
     "Проверяла исправления вместе с разработчиками и документировала решения."),
    ("section", "Избранные проекты"),
    ("bullet", f'<b>FleetManagement:</b> PWA для диспетчеризации автопарка и аналитики на C#, .NET, Blazor WebAssembly и ASP.NET Core. '
     f'{link("https://violettancl.github.io/FleetManagement/app/", "Демо")} | {link(GITHUB + "/FleetManagement", "GitHub")}'),
    ("bullet", f'<b>Smart Route Planner:</b> PWA для оптимизации маршрутов, 132 модульных, интеграционных и браузерных автотеста. '
     f'{link(GITHUB + "/smart-route-planner", "GitHub")}'),
    ("bullet", f'<b>Bloom:</b> коммерческое Android-приложение в бета-версии на Kotlin с озвучкой текста и RTL-локализацией. '
     f'{link("https://violettancl.github.io/bloom-beta/", "Страница бета-версии")}'),
    ("section", "Образование"),
    ("body", "<b>Диплом СПО с отличием, «Информационные системы и программирование», 2026</b><br/>"
     "Московский международный колледж цифровых технологий «Академия ТОП»"),
    ("section", "Языки"),
    ("body", "Греческий и русский — родные, английский — C2, французский — A2"),
]

EL = [
    ("name", "Βιολέττα Νικολάου"),
    ("title", "Προγραμματίστρια Full-Stack .NET"),
    ("availability", "Πλήρως εξ αποστάσεως εργασία και αμειβόμενη πρακτική | Δικαίωμα εργασίας στην ΕΕ χωρίς χορηγία βίζας"),
    ("section", "Επαγγελματικό προφίλ"),
    ("body", "Προγραμματίστρια .NET με εμπειρία στην ανάπτυξη και παράδοση εμπορικών εφαρμογών ιστού. "
     "Αναπτύσσω REST API με C#, ASP.NET Core, Entity Framework Core και SQL Server και διεπαφές με React και TypeScript. "
     "Έχω εμπειρία στην υποστήριξη διασυνδέσεων B2B SaaS με Postman, SQL και αρχεία καταγραφής."),
    ("section", "Τεχνικές δεξιότητες"),
    ("body", "<b>Backend:</b> C#, .NET, ASP.NET Core, REST API, Entity Framework Core (EF Core), LINQ, SignalR, JWT"),
    ("body", "<b>Frontend:</b> JavaScript, TypeScript, React, Next.js, Blazor WebAssembly, HTML, CSS"),
    ("body", "<b>Δεδομένα, δοκιμές και εργαλεία:</b> SQL Server, PostgreSQL, Docker, Git, GitHub Actions, "
     "CI/CD, xUnit, MSTest, Playwright, Postman, Swagger/OpenAPI"),
    ("section", "Επαγγελματική εμπειρία"),
    ("role", "Προγραμματίστρια Full-Stack .NET | Ελεύθερη συνεργασία | Μάρτ. 2025 — σήμερα"),
    ("bullet", "Αναλαμβάνω έργα πελατών από την ανάλυση απαιτήσεων έως την ανάπτυξη, την εγκατάσταση και την υποστήριξη."),
    ("bullet", "DentalClinic: ανέπτυξα API κρατήσεων σε ASP.NET Core, πύλη ασθενών και εργαλεία διαχείρισης. "
     "Υλοποίησα έλεγχο ταυτότητας JWT, πρόσβαση βάσει ρόλων, μεταβολές σχήματος SQL Server και ειδοποιήσεις SignalR."),
    ("bullet", "Ρύθμισα Docker, CI με GitHub Actions και αυτοματοποιημένες δοκιμές. Διερεύνησα σφάλματα μετά την κυκλοφορία."),
    ("body", f'DentalClinic: {link("https://dental-clinic-vjux.onrender.com/", "Εφαρμογή")} | {link(GITHUB + "/DentalClinic", "Αποθετήριο GitHub")}'),
    ("bullet", "Luminol Academy: συμμετέχω στην ανάπτυξη εμπορικού ιστοτόπου για σχολή ψυχολογίας στη Μπλίντα, "
     "με Next.js, React και TypeScript. Εργάζομαι στις σελίδες προγραμμάτων και πόρων και στις διεπαφές "
     f'στα αγγλικά, γαλλικά και αραβικά (RTL). {link("https://luminol-academy-web.vercel.app/en", "Ιστότοπος της σχολής")}'),
    ("role", "Τεχνική υποστήριξη και διασυνδέσεις | AppXite | Δεκ. 2025 — Οκτ. 2026"),
    ("bullet", "Υποστήριξα χρήστες B2B SaaS στα αγγλικά και ρωσικά μέσω αιτημάτων, συνομιλίας και email με Jira και Zendesk."),
    ("bullet", "Αναπαρήγαγα προβλήματα διασυνδέσεων, έλεγξα REST API με Postman και εντόπισα αιτίες με SQL και "
     "αρχεία καταγραφής. Επαλήθευσα διορθώσεις με προγραμματιστές και τεκμηρίωσα λύσεις."),
    ("section", "Επιλεγμένα έργα"),
    ("bullet", f'<b>FleetManagement:</b> PWA για διαχείριση στόλου και ανάλυση δεδομένων με C#, .NET, Blazor WebAssembly και ASP.NET Core. '
     f'{link("https://violettancl.github.io/FleetManagement/app/", "Δοκιμή εφαρμογής")} | {link(GITHUB + "/FleetManagement", "GitHub")}'),
    ("bullet", f'<b>Smart Route Planner:</b> PWA βελτιστοποίησης διαδρομών με 132 αυτοματοποιημένες δοκιμές μονάδας, διασύνδεσης HTTP και περιήγησης. '
     f'{link(GITHUB + "/smart-route-planner", "GitHub")}'),
    ("bullet", f'<b>Bloom:</b> εμπορική εφαρμογή Android σε έκδοση beta με Kotlin, εκφώνηση κειμένου και υποστήριξη RTL. '
     f'{link("https://violettancl.github.io/bloom-beta/", "Σελίδα beta")}'),
    ("section", "Εκπαίδευση"),
    ("body", "<b>Δίπλωμα επαγγελματικής εκπαίδευσης με άριστα, «Πληροφοριακά Συστήματα και Προγραμματισμός», 2026</b><br/>"
     "TOP Academy, Διεθνές Κολέγιο Ψηφιακών Τεχνολογιών Μόσχας"),
    ("section", "Γλώσσες"),
    ("body", "Ελληνικά και ρωσικά — μητρικές γλώσσες, αγγλικά — C2, γαλλικά — A2"),
]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--font-dir", type=Path, default=Path("/usr/share/fonts/truetype/dejavu"))
    args = parser.parse_args()
    pdfmetrics.registerFont(TTFont("CV Sans", str(args.font_dir / "DejaVuSans.ttf")))
    pdfmetrics.registerFont(TTFont("CV Sans Bold", str(args.font_dir / "DejaVuSans-Bold.ttf")))
    pdfmetrics.registerFontFamily("CV Sans", normal="CV Sans", bold="CV Sans Bold")
    styles = {key: style.clone(key) for key, style in STYLES.items()}
    for style in styles.values():
        style.fontName = "CV Sans Bold" if style.fontName.endswith("-Bold") else "CV Sans"

    contact = (f'{link("mailto:" + EMAIL, EMAIL)} | {link(GITHUB, "github.com/ViolettaNcl")} | '
               f'{link(PORTFOLIO, "violetta-cv.onrender.com")}')
    for locale, content in (("RU", RU), ("EL", EL)):
        story = []
        for style, value in content:
            if style == "availability":
                story.append(Paragraph(contact, styles["body"]))
                style = "body"
            story.append(Paragraph(value, styles[style], bulletText="•" if style == "bullet" else None))
        name, title = content[0][1], content[1][1]
        output = OUTPUT.with_name(f"Violetta_Nicolaou_CV_{locale}_ATS.pdf")
        SimpleDocTemplate(
            str(output), pagesize=A4, leftMargin=42, rightMargin=42, topMargin=36, bottomMargin=34,
            title=f"{name} | {title}", author=name, lang=locale.lower(),
        ).build(story)


if __name__ == "__main__":
    main()
