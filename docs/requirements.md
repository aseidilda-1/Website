# Requirements baseline and iteration plan

## Audience, goal, and scope
Audience: internship recruiters, KBTU faculty, fellow students, and other visitors. The primary visitor goal is to understand the student's education, skills, projects, interests, plans, and public contact route. Scope is a static personal portfolio with four languages, responsive navigation, and public project/education content. Exclusions: account creation, authentication, form submission, database, analytics, private documents, personal phone/address, grades, and paid infrastructure.

## Constraints and risks
- The assignment specifies InfinityFree hosting. The student reports using GitHub Pages because InfinityFree did not work; this is an unresolved compliance deviation.
- Only facts supplied by the student are included.
- The school image contains people in the background; their consent and asset rights are not documented.
- Language quality, browser variability, remote font availability, and small-screen overflow are risks.
- A local monochrome redesign and overflow clipping are prepared but not deployed as of this report.

## Functional requirements
- FR-01: A visitor can reach the profile, education, learning/skills, activities, projects, future plans, contact, and privacy content from the home page.
- FR-02: The education section identifies KBTU, Information Systems, study years 2024–2028, current year 3, and the named high school and graduation year.
- FR-03: The projects section presents five supplied projects with truthful descriptions and technology labels; it notes unpublished/inactive projects.
- FR-04: A visitor can switch among Kazakh, Russian, English, and French from the persistent main header.
- FR-05: Language switching updates page language, metadata/title, navigation, main copy, and image alternatives.
- FR-06: A visitor can navigate to sections using visible links; the mobile menu opens, closes, and closes after a section is chosen.
- FR-07: A visitor can open the public GitHub profile as the contact method.
- FR-08: The page presents a short privacy statement and stores only the selected language locally.

## Non-functional requirements
- NFR-01 Responsiveness: no horizontal overflow at 320–430 px; desktop usable from 1024 px.
- NFR-02 Usability: persistent navigation, clear sections, readable contrast, equivalent language structure.
- NFR-03 Accessibility: semantic landmarks, one h1, logical heading hierarchy, descriptive alternatives, keyboard access, reduced-motion support.
- NFR-04 Privacy: no form, backend, analytics, phone, home address, grades, or private identifiers; only language preference in localStorage.
- NFR-05 Security: no secrets or authentication; external new-tab links use noopener/noreferrer; all public links use HTTPS.
- NFR-06 Performance: static files, no build-time runtime dependency; defer the school image; retain system-font fallback.
- NFR-07 Maintainability: stable section IDs, reusable CSS classes, parallel translation dictionaries, instructions in README and AGENTS.

## User stories and acceptance criteria
- US-01 Recruiter: Given the home page, when I scan the introduction, then I can identify the student's name, major, location, and internship intent (AC-01).
- US-02 Visitor: Given any main section, when I use the header navigation, then the selected section is reached and the URL fragment matches its stable ID (AC-02).
- US-03 Kazakh/Russian/English/French visitor: Given the language control, when I select a language, then the document lang, title, navigation, and essential copy update consistently (AC-03).
- US-04 Mobile visitor: Given a 320–430 px viewport, when I open and use the menu, then controls fit the screen and choosing a link closes the menu (AC-04).
- US-05 Project reviewer: Given the project section, when I inspect a card, then its description and stack match facts supplied by the student, and unpublished/inactive status is clear (AC-05).
- US-06 Privacy-conscious visitor: Given the contact section, when I inspect contact options, then only the public GitHub link is offered and the privacy statement explains local language storage (AC-06).

## Prioritized backlog
P1: factual portfolio content; P1: four-language switching; P1: navigation/sections; P1: responsive layout; P1: safe public contact and privacy; P2: project/education imagery; P2: accessibility and reduced-motion; P2: deployment and evidence package.

## Iterations
The source history shows an initial implementation and a name-order correction. The user reports making additional small edits that are not distinguishable in the commit history. The following two-iteration plan is a retrospective reconstruction, not evidence that formal Agile ceremonies occurred.
- Iteration 1: single-page content, four language dictionaries, section navigation, image use, responsive CSS, and initial GitHub Pages deployment.
- Iteration 2: student-reported manual edits, name correction, screenshot review, responsive audit, and current local monochrome/overflow correction. The latter is not yet committed/pushed.
No teacher checkpoint approvals or feedback were supplied.
