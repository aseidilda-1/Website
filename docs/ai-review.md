# AI-assisted review and decisions

This record is based on the actual chat and observed source. It does not claim an independent agent, a second model, or a review run that did not happen.

## Accepted
1. Use a simple static page with no login, database, form, or backend. Reason: a personal portfolio does not need those features; this reduces code and privacy exposure. Evidence: index.html has no forms; TC-16.
2. Provide Kazakh, Russian, and English and keep a fourth French option requested by the student. Reason: three are assignment requirements, French was explicitly requested. Evidence: live language checks TC-03–TC-06.
3. Use responsive navigation and semantic sections; respect reduced-motion preference. Reason: usable desktop/mobile experience and accessibility. Evidence: TC-02, TC-10, TC-13, TC-15.
4. Use GitHub as the contact method rather than publishing a phone number or personal email. Reason: the student's supplied public profile is sufficient and avoids exposing extra contact data.

## Corrected
- The first displayed name order was “Сейділда Ақылбек,” and the about text introduced the wrong word as the given name. The student clarified that Ақылбек is the given name and Сейділда the surname. The source and locale-specific introductions were then corrected to “Ақылбек Сейділда” / “My name is Akylbek Seidilda” / “Je m’appelle Akylbek Seidilda.” Evidence: current index.html; live DOM observations in TC-03–TC-06.

## Rejected or overridden
- The assignment's InfinityFree workflow was first discussed, but the student reported InfinityFree did not work and chose GitHub Pages. That choice was followed for the live website. It is a user-directed hosting deviation from the assignment, not a claim that InfinityFree was used. Evidence: user statement in the chat; live page at the GitHub Pages URL.

## Review finding
- Browser review found horizontal overflow caused by hero decoration. A local CSS clipping change is prepared, along with the requested monochrome restyle. It has not been deployed or verified in a browser. See docs/test-results.md.
