# Project instructions

## Scope
Maintain a small static portfolio for Ақылбек Сейділда. Do not add authentication, a database, user tracking, a backend, a contact form, or unapproved personal facts. The live host is GitHub Pages. Assignment host requirements and deviations are documented in docs/known-status.md.

## Files and conventions
- Keep the deliverable deployable as static files. index.html is the entry point.
- Keep language strings complete and parallel in ru, kk, en, fr dictionaries.
- Preserve semantic landmarks, one page-level h1, section IDs, descriptive image alt text, and keyboard-usable controls.
- Keep CSS responsive and honor prefers-reduced-motion.
- Avoid external packages. Google Fonts is an optional external dependency; system-font fallbacks must remain usable.
- Never add fabricated achievements, courses, testing, teacher approvals, AI conversations, or deployment evidence.
- Do not commit secrets or private contact information.
- User photos must only be published with the student's permission; obtain consent before publishing identifiable third parties.

## Commands
- Local preview: open index.html in a browser.
- No build step is used.
- Test procedure and current results: docs/test-results.md.

## Acceptance criteria
- HTTPS page loads with all local assets.
- RU, KK, EN, and FR language selection updates document language, title, essential copy, navigation, and image alternatives.
- All section navigation targets resolve.
- Mobile layout has no horizontal overflow at 320–430 CSS px.
- Desktop layout works at 1024 CSS px and above.
- Local screenshots and the public page correspond to the same source revision before claiming launch evidence.
- Keep status labels accurate: not tested, blocked, fail, pass, and not applicable.
