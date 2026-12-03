# Personal portfolio — Ақылбек Сейділда

A static, single-page portfolio for internship applications and a university software-engineering assignment.

## Live page
https://aseidilda-1.github.io/Website/

## Source layout
- index.html — semantic page, four language dictionaries, styling, and lightweight interactions.
- assets/ — student-supplied portrait and school photograph.
- docs/ — requirements, privacy review, design sources, and test record.
- evidence/screenshots/ — screenshots supplied by the student.
- submission/ — final report, AI-use record, source package, and demo notes.

## Run locally
Open index.html in a modern browser. No build step, backend, database, authentication, or package installation is required.

## Publish
GitHub Pages is the current host, chosen by the student after InfinityFree did not work for them. The assignment specification names InfinityFree as a required host, so GitHub Pages is a documented deviation, not evidence of compliance with that hosting requirement. To publish changes, commit and push the repository's Pages source branch.

## Languages
Kazakh (kk), Russian (ru), English (en), and French (fr). The required three are Kazakh, Russian, and English; French is an additional user-requested version. The preference is stored in browser localStorage.

## Verification status
See docs/test-results.md and submission/01_Report.pdf. The public build was reviewed on 2026-12-03. Review found horizontal overflow and an earlier name-order defect. The current local source includes the name correction, proposed overflow clipping, and monochrome restyle; the latest visual/mobile changes have not yet been pushed or rechecked on the deployed page. Do not treat them as deployed.

## Public content and privacy
The page displays the student's name, education, school, project descriptions, interests, goals, and public GitHub profile at the student's request. It contains no contact form, backend, or private phone/address data. The language preference is the only locally persisted value. Asset ownership and consent for people visible in the school photograph still need confirmation; see docs/content-and-privacy.md.
