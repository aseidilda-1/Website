# Requirements traceability and test record

Date: 2026-12-03. Target: the student's deployed HTTPS page, https://aseidilda-1.github.io/Website/. Observed with the Codex in-app Chromium browser. The student-supplied screenshots are separate evidence captured from the published site. The tests below record only observed behavior.

## Acceptance-criteria traceability
| Acceptance criterion | Test | Expected | Actual | Status | Evidence |
|---|---|---|---|---|---|
| AC-01 Identify student, major, location, internship intent | TC-01, TC-03 | Main intro and metadata visible | Page and Russian intro/title loaded | Pass | Browser DOM review; desktop-ru.png |
| AC-02 Reach sections with stable anchor URLs | TC-02, TC-09, TC-10 | Eight sections resolve; chosen link sets fragment | All section IDs and anchor targets exist; mobile Projects click sets #projects and closes menu | Pass | Browser DOM interaction |
| AC-03 Four locales update document language/title/nav/content | TC-03 through TC-06 | Selected locale updates key interface and profile copy | ru, kk, en, fr lang/title/nav/lead/about/portrait alt changed | Pass | Browser DOM observations; desktop-kk.png; mobile-en.jpg; mobile-fr.jpg |
| AC-04 Responsive menu/layout at mobile widths | TC-10, TC-11 | No overflow; menu works | Menu works; horizontal overflow found on small/intermediate widths | Fail overall | Browser measurements; mobile screenshots |
| AC-05 Accurate project descriptions and stacks | TC-18 | Five cards use supplied descriptions/stacks/status | Five cards present; unpublished internship system and inactive club bot are labeled | Pass, content reviewed | Browser DOM; source |
| AC-06 Public GitHub contact and privacy explanation | TC-08, TC-19 | Public GitHub link; short privacy statement; no unnecessary form | HTTPS GitHub links use noopener/noreferrer; privacy notice present; no forms | Pass | Browser DOM inspection |
| NFR-03 Landmark and image-alt basics | TC-07, TC-13, TC-16 | Landmarks, one h1, image alternatives and reduced-motion rule | Structure and rule present; no screen-reader test | Partial | Browser DOM and CSS inspection |

## Executed checks
| ID | Check and expected result | Actual result | Status |
|---|---|---|---|
| TC-01 | Open the public page over HTTPS and read its title | Page opened at the supplied HTTPS URL; title displayed Ақылбек Сейділда · разработчик ПО | Pass |
| TC-02 | Confirm required main sections exist | home, about, skills, projects, education, activities, future, contact were present | Pass |
| TC-03 | Select Russian and inspect lang/title/nav/lead/about/alt | Russian language and copy were present | Pass |
| TC-04 | Select Kazakh and inspect lang/title/nav/lead/about/alt | Kazakh language and copy were present | Pass |
| TC-05 | Select English and inspect lang/title/nav/lead/about/alt | English language and copy were present | Pass |
| TC-06 | Select French and inspect lang/title/nav/lead/about/alt | French language and copy were present | Pass |
| TC-07 | Check meaningful images load | Portrait and school photo complete with natural widths 1200 and 720 px | Pass |
| TC-08 | Inspect external new-tab links | All checked GitHub links were HTTPS, target blank, and used noopener/noreferrer | Pass |
| TC-09 | Check in-page fragment targets | No anchor link pointed to a missing ID | Pass |
| TC-10 | At 390 px, open mobile menu, select Projects, check close and fragment | Menu opened, six navigation links were present, selecting Projects set #projects and closed the menu | Pass |
| TC-11 | Check horizontal overflow at mobile/intermediate sizes | Overflow observed at 390 px (document width reported as 448 px in the direct check) and at 1024 px (document width 1090 px). A later viewport sweep returned stale innerWidth for some intermediate steps; those individual sizes are not claimed as separately verified. | Fail |
| TC-12 | Check desktop width 1440 px | document width 1425 px, no horizontal overflow | Pass |
| TC-13 | Check landmark and heading basics | One main, header, nav, footer, one h1; headings followed h1, h2, h3 order | Pass |
| TC-14 | Read browser console warnings/errors | No error or warning entries returned | Pass |
| TC-15 | Check reduced-motion support | A prefers-reduced-motion rule exists in CSS; operating-system preference was not toggled | Pass, source-level only |
| TC-16 | Validate forms | No forms exist; validation is not applicable | N/A |
| TC-17 | Check across multiple browser engines | Only the in-app Chromium engine was used in this review; cross-browser comparison not performed | Not run |
| TC-18 | Review project descriptions/status | Five cards and supplied stacks/status were visible in the page DOM | Pass, content review |
| TC-19 | External user test | Student reports one other person tested and found no problems; scenario, device, browser, date, and notes were not recorded | Pass, student-reported with limited detail |

## Defect and follow-up
- D-01: Hero orbital decoration expanded the document beyond the viewport. It caused horizontal overflow on the deployed build at the tested narrow/intermediate widths.
- Local source correction: clip the hero's decorative overflow and apply a monochrome theme. This change is currently local only. It has not been pushed and the corrected build has not been browser-tested; therefore it is not marked fixed or deployed.
- No network/API failure, form validation, authentication, or backend error path exists to exercise. Storage-denial behavior, keyboard-only use, and screen-reader behavior were not tested.

## Test-evidence references
- Student-supplied screenshots: evidence/screenshots/desktop-ru.png, desktop-kk.png, mobile-en.jpg, mobile-fr.jpg, mobile-activities-en.jpg.
- Live interactive checks: conducted on the supplied public URL using the Codex in-app Chromium browser on 2026-12-03.
- Exact live HEAD could not be fetched from GitHub during this session because DNS/network access failed. Local HEAD at review was ee0fbc5b732e799a4b1cec56fba9634731c0342b and origin/main pointed to the same local object.
