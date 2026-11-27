<div align="center">

# Violetta CV

**Interactive developer portfolio · Web, mobile, APIs & automation**

[![Portfolio](https://img.shields.io/badge/Portfolio-Visit%20website-7c5cff?style=flat-square)](https://violetta-cv.vercel.app/#work)
[![CI](https://github.com/ViolettaNcl/violetta-cv/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/ViolettaNcl/violetta-cv/actions/workflows/ci.yml)
![Next.js](https://img.shields.io/badge/Next.js-16-111827?style=flat-square)
![React](https://img.shields.io/badge/React-19-087ea4?style=flat-square)
![TypeScript](https://img.shields.io/badge/TypeScript-5-3178c6?style=flat-square)

[Live portfolio](https://violetta-cv.onrender.com/) · [Render mirror](https://violetta-cv.onrender.com) · [Developer guide](docs/README.md) · [GitHub profile](https://github.com/ViolettaNcl)

</div>

Personal full-stack developer portfolio and interactive business card. Built to present commercial and independent projects, explain their engineering decisions, and make it easy to contact the developer.

## Explore the site

| Area | Purpose |
| --- | --- |
| [Work](https://violetta-cv.vercel.app/#work) | Project cards, case studies, real screenshots and demo/source links |
| [Services](https://violetta-cv.vercel.app/#services) | Web, mobile, APIs, bots, websites and interactive products |
| [About](https://violetta-cv.vercel.app/#about) | Experience, technology toolbox and downloadable CV |
| [Playground](https://violetta-cv.vercel.app/#playground) | Interactive terminal |
| [Contact](https://violetta-cv.vercel.app/#contact) | Project or hiring enquiry |

English, Russian and Greek localization; dark and light themes; optional UI sounds; reduced-motion support. Three.js particle visuals follow the scroll narrative, while case galleries include a lightbox. The contact form uses FormSubmit with an email fallback.

## Featured work

### [DentalClinic](https://github.com/ViolettaNcl/DentalClinic)
Commercial platform for a dental practice: ASP.NET Core 9, EF Core, SQL Server, JWT and roles, SignalR, booking bot, AI consultant, 5 languages.

### Bloom
Commercial private Android app (Kotlin) for a children's development academy: English, Arabic (RTL) and French, Text-to-Speech, visual day planner, access by activation code. [Beta](https://violettancl.github.io/bloom-beta/)

### [Smart Route Planner](https://github.com/ViolettaNcl/smart-route-planner)
Route-planning PWA with 2-opt optimisation, OSRM routing, MLP and K-Means built from scratch, 132 automated tests and CI.

### [FleetManagement V6.3 Enterprise](https://github.com/ViolettaNcl/FleetManagement)

[![FleetManagement V6.3 — actual overview capture](public/img/work-fleet.webp)](https://violettancl.github.io/FleetManagement/app/)

[Live application](https://violettancl.github.io/FleetManagement/app/) · [Source code](https://github.com/ViolettaNcl/FleetManagement) · [Project website](https://violettancl.github.io/FleetManagement/)

A modular fleet operations engineering project evolved from the original WPF application. The current version includes 26 modules, dispatch, resource planning, route optimization, analytics, digital twin simulation and synthetic maintenance/ETA ML experiments.

**Stack:** C# · .NET 10 · Blazor WebAssembly · ASP.NET Core · EF Core · ML.NET · SQLite / SQL Server.

The public PWA is a standalone synthetic-data demo; the connected API and ML trainer are separate local tools. The screenshot above is from the project's successful V6.3 browser CI, not a generated UI mockup. [Evidence and gallery](https://github.com/ViolettaNcl/FleetManagement/blob/master/docs/visuals/README.md).

## Architecture

~~~mermaid
flowchart TB
  V[Visitor] --> S[Static Next.js portfolio]
  S --> C[Localized content and case studies]
  S --> I[React interactions and Three.js]
  S --> A[Local WebP assets and PDF CV]
  S --> F[FormSubmit / email fallback]
  C --> P[External project demos and repositories]
~~~

The portfolio exports static files to `out/`. It does not host the showcased projects' backends or databases.

| Layer | Technology |
| --- | --- |
| Application | Next.js 16 · React 19 · TypeScript |
| Visuals | Three.js · CSS · Lucide icons · WebP |
| Hosting | Static export · Vercel / Render |
| Quality | ESLint · TypeScript · GitHub Actions |
| Discovery | SEO metadata · Open Graph · sitemap · robots.txt |

## Local development

Requirements: Node.js 20.9 or newer (Node 22 is used in CI) and npm.

~~~bash
git clone https://github.com/ViolettaNcl/violetta-cv.git
cd violetta-cv
npm ci
npm run dev
~~~

Open http://localhost:3000.

## Verify and build

~~~bash
npm run lint
npm run typecheck
npm run build
~~~

The production build generates `out/`. Use a static HTTP server to preview the export, for example `python -m http.server 8080 --directory out` if Python is installed. The existing GitHub Actions workflow runs the install, lint, type check and production build. [CI history](https://github.com/ViolettaNcl/violetta-cv/actions/workflows/ci.yml).

## Documentation

[Developer guide](docs/README.md) — source map, editing project content, deployment, asset provenance and release checklist.

## Contact

- Name: Violetta Nicolaou
- Email: [violettanicolaou@gmail.com](mailto:violettanicolaou@gmail.com)
- Telegram: [@Violet111](https://t.me/Violet111)
- GitHub: [ViolettaNcl](https://github.com/ViolettaNcl)
