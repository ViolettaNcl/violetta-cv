# Violetta CV — developer guide

[Project README](../README.md) · [Live portfolio](https://violetta-cv.vercel.app/#work) · [Render mirror](https://violetta-cv.onrender.com)

## Source map

| File / directory | Responsibility |
| --- | --- |
| [app/page.tsx](../app/page.tsx) | Main page and section composition |
| [app/content.ts](../app/content.ts) | Project cards, localization, services, experience and CV references |
| [app/content-extra.ts](../app/content-extra.ts) | Case studies, image captions, FAQ and testimonials |
| [app/CaseModal.tsx](../app/CaseModal.tsx) | Case details and screenshot lightbox |
| [app/ParticleField.tsx](../app/ParticleField.tsx) | Three.js visual scene |
| [app/prefs.ts](../app/prefs.ts) | Theme and sound preferences |
| [app/ContactForm.tsx](../app/ContactForm.tsx) | Enquiry form and email fallback |
| [app/Terminal.tsx](../app/Terminal.tsx) | Interactive terminal |
| [app/globals.css](../app/globals.css) | Layout, responsive styling and themes |
| [public/img](../public/img) | Local optimized artwork and screenshots |
| [next.config.ts](../next.config.ts) | Static export and image settings |
| [render.yaml](../render.yaml) | Render static-site blueprint |
| [.github/workflows/ci.yml](../.github/workflows/ci.yml) | Install, lint, typecheck and build |

## Updating a project

1. Edit the existing object in `projects` in `app/content.ts`. Preserve its title if it is also a key in `cases`.
2. Keep the summary, kicker and proof available in English, Russian and Greek. Use `live` for the public demo, `repo` for source and optional `badge` for the logo.
3. Edit only the matching case in `app/content-extra.ts`. Supply localized captions and actual screenshot dimensions.
4. Save WebP assets in `public/img` or `public/img/cases`; reference them by their public URL paths.
5. Check the project card, modal, gallery, external links and all three languages. Use the existing components rather than duplicating their layout.

## FleetManagement media provenance

The case includes actual individual browser CI captures from the verified FleetManagement V6.3 release revision [f2cea2b](https://github.com/ViolettaNcl/FleetManagement/commit/f2cea2bfe5334fed0e056feb142e56db8fc470c0). The real screenshots are viewport crops of synthetic-data scenarios. The two dark lab design previews are AI-generated illustrations, not browser screenshots or measurement evidence. The original logo is the approved transparent brand master.

| Portfolio asset | Source asset | Dimensions |
| --- | --- | --- |
| `work-fleet.webp` | `dashboard-dark-viewport.webp` | 1440 × 900 |
| `cases/fleet-1.webp` | `vehicles-cards-viewport.webp` | 1440 × 900 |
| `cases/fleet-2.webp` | `optimization-dark-concept.webp` (design preview) | 1586 × 992 |
| `cases/fleet-3.webp` | `digital-twin-viewport.webp` | 1440 × 900 |
| `cases/fleet-4.webp` | `machine-learning-dark-concept.webp` (design preview) | 1586 × 992 |
| `cases/fleet-5.webp` | `mobile-dashboard-viewport.webp` | 320 × 844 |
| `fleet-badge.webp` | `fleet-logo-master.webp` | 512 × 512 |

[Source screenshot manifest](https://github.com/ViolettaNcl/FleetManagement/blob/master/docs/visuals/screenshots-manifest.json) · [Original CI run](https://github.com/ViolettaNcl/FleetManagement/actions/runs/46058985349) · [Live demo](https://violettancl.github.io/FleetManagement/app/)

The copied image blobs retain their original Git hashes. [Dark design preview provenance](https://github.com/ViolettaNcl/FleetManagement/tree/master/docs/assets/design-previews). The original lab browser captures remain in the FleetManagement evidence gallery. The public demo does not connect to the local fleet API or serve trained ML models.

## Deployment and configuration

- Node 22 matches the configured CI and Render environment.
- Run `npm ci`, then `npm run build`. Next.js static export produces `out/`.
- Render uses the checked-in blueprint, `main` branch, auto-deploy and `./out` publish directory. Vercel is the canonical site in the Next.js metadata.
- Analytics is included only when the Vercel environment flag is present. The enquiry form uses the external FormSubmit service; verify it separately with a controlled test submission. No new backend, secrets or hosting settings are required for a project card update.
- Roll back a problematic content update with a normal Git revert; do not rewrite shared history.

## Release checklist

- [ ] `npm ci`, `npm run lint`, `npm run typecheck`, `npm run build`.
- [ ] Open the static export at phone, tablet and desktop widths.
- [ ] Verify EN/RU/EL, both themes, case modal and keyboard/lightbox navigation.
- [ ] Verify image loading and demo/source links.
- [ ] Confirm the hosting deployment before reporting a public update.

This is a manual review checklist, not a claim that every check is automated. Existing CI covers lint, typecheck and build.
