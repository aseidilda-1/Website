from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT, TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
                                PageBreak, Image, KeepTogether, HRFlowable)
from reportlab.lib.utils import ImageReader
import re, zipfile, os

ROOT=Path(r"C:\Users\Akyl\Desktop\University\Website")
OUT=ROOT/"submission"
OUT.mkdir(exist_ok=True)
(OUT/"04_Demo.txt").write_text(
"""Software Engineering — TSIS #01 demo

Public HTTPS URL: https://aseidilda-1.github.io/Website/
Source repository: https://github.com/aseidilda-1/Website
Vibe-coding platform: Codex desktop, GPT-6-based model (exact model selector state was not captured).
Local commit at review: ee0fbc5b732e799a4b1cec56fba9634731c0342b
Launch date: the student reports the page is deployed; exact first publication date was not recorded. The URL was reachable on 2026-12-03.
Hosting: GitHub Pages, selected by the student after InfinityFree did not work. The assignment specifies InfinityFree; this remains a hosting deviation.
Current release limitation: after reviewing the deployed page, a narrow/intermediate-width horizontal overflow was found. A CSS clipping correction and the requested monochrome restyle are present in the local source snapshot but are not committed/pushed or rechecked on the public URL. The hosted page therefore does not yet represent the final local snapshot.
Test credentials: none; the site has no login.
Known limitations: only one browser engine was tested; screen-reader and keyboard-only tests were not performed; the second-person user test was reported as problem-free but its scenario/device/browser were not recorded; consent and image rights for the school photo's background people were not established; InfinityFree requirement is unmet.
""",encoding="utf-8")

FONT_REG="C:/Windows/Fonts/arial.ttf"
FONT_BOLD="C:/Windows/Fonts/arialbd.ttf"
FONT_ITALIC="C:/Windows/Fonts/ariali.ttf"
pdfmetrics.registerFont(TTFont("Arial",FONT_REG))
pdfmetrics.registerFont(TTFont("Arial-Bold",FONT_BOLD))
pdfmetrics.registerFont(TTFont("Arial-Italic",FONT_ITALIC))
pdfmetrics.registerFontFamily("Arial",normal="Arial",bold="Arial-Bold",italic="Arial-Italic",boldItalic="Arial-Bold")
PAGE_W,PAGE_H=A4
INK=colors.HexColor("#171717")
MID=colors.HexColor("#5c5c5c")
LINE=colors.HexColor("#d5d5d5")
PALE=colors.HexColor("#f2f2f2")
DARK=colors.HexColor("#242424")
styles=getSampleStyleSheet()
styles.add(ParagraphStyle(name="CoverTitle",fontName="Arial-Bold",fontSize=26,leading=31,textColor=INK,spaceAfter=8))
styles.add(ParagraphStyle(name="SubTitle",fontName="Arial",fontSize=12,leading=17,textColor=MID,spaceAfter=14))
styles.add(ParagraphStyle(name="H1x",fontName="Arial-Bold",fontSize=17,leading=21,textColor=INK,spaceBefore=10,spaceAfter=8,keepWithNext=True))
styles.add(ParagraphStyle(name="H2x",fontName="Arial-Bold",fontSize=11.5,leading=15,textColor=INK,spaceBefore=8,spaceAfter=5,keepWithNext=True))
styles.add(ParagraphStyle(name="Bodyx",fontName="Arial",fontSize=8.6,leading=12.2,textColor=INK,spaceAfter=5))
styles.add(ParagraphStyle(name="Smallx",fontName="Arial",fontSize=7.4,leading=10,textColor=INK,spaceAfter=2))
styles.add(ParagraphStyle(name="Tinyx",fontName="Arial",fontSize=6.7,leading=8.7,textColor=INK))
styles.add(ParagraphStyle(name="Callout",fontName="Arial",fontSize=8.5,leading=12,textColor=INK,backColor=PALE,borderColor=LINE,borderWidth=.5,borderPadding=8,spaceBefore=4,spaceAfter=8))
styles.add(ParagraphStyle(name="TableHead",fontName="Arial-Bold",fontSize=7,leading=8.5,textColor=colors.white))
styles.add(ParagraphStyle(name="TableCell",fontName="Arial",fontSize=6.8,leading=8.5,textColor=INK))
styles.add(ParagraphStyle(name="TableCellSmall",fontName="Arial",fontSize=6.2,leading=7.7,textColor=INK))
styles.add(ParagraphStyle(name="QuotePrompt",fontName="Arial",fontSize=8,leading=11.2,textColor=INK,leftIndent=6,rightIndent=4,spaceAfter=5))
styles.add(ParagraphStyle(name="Role",fontName="Arial-Bold",fontSize=7.2,leading=9,textColor=MID,spaceBefore=4,spaceAfter=2))

def esc(s):
    return str(s).replace("&","&amp;").replace("<","&lt;").replace(">","&gt;").replace("\n","<br/>")
def P(s,style="Bodyx"):
    return Paragraph(esc(s),styles[style])
def rich(s,style="Bodyx"):
    return Paragraph(s,styles[style])
def header_footer(canvas,doc):
    canvas.saveState()
    canvas.setStrokeColor(LINE)
    canvas.setLineWidth(.45)
    canvas.line(18*mm,15*mm,PAGE_W-18*mm,15*mm)
    canvas.setFont("Arial",7)
    canvas.setFillColor(MID)
    canvas.drawString(18*mm,10*mm,"TSIS #01  |  Ақылбек Сейділда")
    canvas.drawRightString(PAGE_W-18*mm,10*mm,f"{doc.page}")
    canvas.restoreState()
def make_doc(path,story):
    doc=SimpleDocTemplate(str(path),pagesize=A4,rightMargin=18*mm,leftMargin=18*mm,topMargin=17*mm,bottomMargin=21*mm,title=path.stem,author="Ақылбек Сейділда")
    doc.build(story,onFirstPage=header_footer,onLaterPages=header_footer)
def table(rows,widths,small=False):
    converted=[]
    for ri,row in enumerate(rows):
        st="TableHead" if ri==0 else ("TableCellSmall" if small else "TableCell")
        converted.append([Paragraph(esc(cell),styles[st]) for cell in row])
    t=Table(converted,colWidths=widths,repeatRows=1,hAlign="LEFT",splitByRow=1)
    t.setStyle(TableStyle([
        ("BACKGROUND",(0,0),(-1,0),DARK),("GRID",(0,0),(-1,-1),.35,LINE),
        ("VALIGN",(0,0),(-1,-1),"TOP"),("LEFTPADDING",(0,0),(-1,-1),5),
        ("RIGHTPADDING",(0,0),(-1,-1),5),("TOPPADDING",(0,0),(-1,-1),4),
        ("BOTTOMPADDING",(0,0),(-1,-1),4),
        ("ROWBACKGROUNDS",(0,1),(-1,-1),[colors.white,PALE])
    ]))
    return t

reflection="""At the beginning, I supplied my education, projects, skills, interests, and career goals, then clarified the visual direction and which information could be public. The first usable version was a static one-page portfolio with Russian, Kazakh, English, and French text, project cards, education, interests, goals, GitHub contact, and a privacy note. The assistant generated that initial source in index.html. I reviewed the result, made some edits myself, and committed and pushed the site to GitHub Pages. The exact percentage of code written by each of us cannot be established from the available commit history, so I do not assign a 50/50 split.

The assignment named InfinityFree as the required host. InfinityFree did not work for me, so I chose GitHub Pages and published the website there. The public HTTPS page was reachable during the review. I supplied desktop screenshots in Russian and Kazakh, and mobile screenshots in English, French, and for the interests section. They show the published page at that time, including its language-specific content and mobile presentation.

In the browser review, I checked the four language options, document language and title, navigation labels, profile copy, section anchors, image loading, external GitHub link attributes, mobile menu behavior, page landmarks, heading order, and console messages. The checks found a horizontal overflow on a narrow and intermediate viewport. A second person reportedly tried the site and found no problems, but I did not record their device, browser, actions, or test notes. The screenshots and quick review do not replace a full screen-reader, keyboard-only, or cross-browser test.

The current project still has limitations. GitHub Pages differs from the hosting requirement in the specification. The teacher checkpoints and approvals were not recorded. I did not provide a course list because I had not supplied one. I also have not documented the photographer or permission basis for the two supplied images; people are visible in the background of the school photo, so their consent should be resolved before wider use. The name order was corrected after I clarified that Ақылбек is my given name and Сейділда is my surname.

After reviewing the overflow, I prepared a local CSS fix and changed the palette to a quieter black-and-white style. Those local changes have not been pushed or re-tested on the public site, so the current hosted version is not yet the final local version. My next step is to inspect the local update at 320, 390, 768, and 1024 pixels, check it with keyboard navigation and another browser, resolve the school-photo rights question, then push the verified release and capture new screenshots. I will also decide whether I can satisfy the InfinityFree requirement or record the deviation with my instructor."""
word_count=len(re.findall(r"\b[\w’'-]+\b",reflection))
print("Reflection word count:",word_count)

# 01 Report
s=[]
s += [Spacer(1,22*mm),P("SOFTWARE ENGINEERING · TSIS #01","Mono" if "Mono" in styles else "SubTitle"),
      rich("Personal Portfolio<br/>Requirements, Design, Test &amp; Launch Record","CoverTitle"),
      P("Ақылбек Сейділда  ·  Information Systems  ·  KBTU","SubTitle"),
      HRFlowable(width="100%",thickness=1,color=LINE,spaceBefore=4,spaceAfter=10)]
s += [P("Project URL: https://aseidilda-1.github.io/Website/"),
      P("Source repository: https://github.com/aseidilda-1/Website"),
      P("Review date: 2026-12-03"),
      P("This report reflects the available source, live browser observations, student statements, and supplied screenshots. Unknowns are marked instead of inferred.","Callout"),
      P("Executive summary","H1x"),
      P("A static portfolio presents the student’s supplied profile in four languages. The public page was reachable over HTTPS on GitHub Pages. The assignment requires InfinityFree; the student reports choosing GitHub Pages because InfinityFree did not work. A browser review exercised the deployed page and identified horizontal overflow at narrow/intermediate widths. A local monochrome theme and overflow clipping have been prepared but are not deployed or browser-verified; the Definition of Done is therefore not met."),
      P("1. Requirements baseline","H1x"),
      P("Audience: internship recruiters, KBTU faculty, peers, and interested visitors. Primary goals: understand education, projects, skills, interests, future direction, and contact route. Scope: static public portfolio, responsive, four languages. Exclusions: login, form, backend, database, analytics, private identifiers, grades, and personal phone/address."),
      P("Functional requirements","H2x")]
fr=[("FR-01","Reach profile, education, skills, activities, projects, plans, contact/privacy from home."),
("FR-02","Show KBTU, Information Systems, study years 2024–2028, year 3, previous school and graduation year."),
("FR-03","Show five supplied project descriptions and technology labels; flag unpublished/inactive work."),
("FR-04","Switch KK/RU/EN/FR from the persistent header."),
("FR-05","Update document lang, title/metadata, navigation, essential copy, and image alternatives."),
("FR-06","Navigate by stable anchors; mobile menu opens, closes, and closes after link selection."),
("FR-07","Offer the supplied public GitHub profile as the contact route."),
("FR-08","Display a privacy notice and store only language preference locally.")]
s.append(table([["ID","Requirement"]]+[list(r) for r in fr],[22*mm,153*mm],True))
s += [Spacer(1,5),P("Non-functional requirements","H2x")]
nfr=[("NFR-01","Responsive: no overflow at 320–430 px; usable desktop from 1024 px."),
("NFR-02","Usable section navigation and equivalent language structure."),
("NFR-03","Semantic landmarks, one h1, logical headings, meaningful image alternatives, keyboard use, reduced-motion support."),
("NFR-04","No form/backend/analytics or private contact data; only locale preference in localStorage."),
("NFR-05","No secrets/authentication; HTTPS links; noopener/noreferrer on new tabs."),
("NFR-06","Static assets, no build runtime; system-font fallback."),
("NFR-07","Maintainable section IDs, shared CSS, parallel language dictionaries, README and AGENTS.")]
s.append(table([["ID","Requirement"]]+[list(r) for r in nfr],[22*mm,153*mm],True))
s += [P("User stories and acceptance criteria","H2x")]
stories=[
("US-01 / AC-01","As a recruiter, I can identify the student's name, major, location, and internship intent from the home section."),
("US-02 / AC-02","Given a main section, when I select a header link, then the matching stable section ID becomes the URL fragment."),
("US-03 / AC-03","Given the language selector, when I choose KK/RU/EN/FR, then document language, title, navigation, and main copy update."),
("US-04 / AC-04","Given a 320–430 px screen, when I use the menu, then the menu fits and closes after a section is selected."),
("US-05 / AC-05","Given a project card, when I review it, then its description/stack reflects supplied facts and unpublished/inactive status is clear."),
("US-06 / AC-06","Given the contact area, when I look for contact, then I find public GitHub and a privacy explanation without a form.")]
s.append(table([["Story / AC","Given / When / Then acceptance statement"]]+[list(r) for r in stories],[36*mm,139*mm],True))
s += [PageBreak(),P("2. Backlog and iterations","H1x"),
      P("Prioritized backlog: P1 factual profile; P1 four-language switching; P1 navigation; P1 responsive behavior; P1 public GitHub/privacy; P2 visuals; P2 accessibility/reduced motion; P2 hosting and evidence package."),
      P("Iteration plan: Iteration 1 covers page structure, languages, sections, images, responsive styling, and initial publication. Iteration 2 covers student edits, name-order correction, screenshot review, mobile audit, and local overflow/monochrome improvements. This is a retrospective reconstruction from a small commit history; it does not evidence formal Agile ceremonies."),
      P("Supervision checkpoints","H2x"),
      P("No teacher feedback or approval was supplied for checkpoints 01–05. None is claimed as approved. Requirements, design, prototype, quality, and launch reviews remain unverified as teacher-supervised events."),
      P("3. Content inventory and privacy","H1x"),
      P("Four locales are present: Kazakh (required), Russian (required), English (required), and French (student-requested). Content covers identity; KBTU/major/year; school and graduation year; skills/technology; five projects; reading, chess, programming; school olympiads; former chess club; career goals; GitHub; and privacy. No courses were listed because none were supplied."),
      P("Public details were explicitly approved by the student. Personal phone, home address, grades, private documents, and private identifiers are omitted. GitHub is the contact route. The language preference is stored in browser localStorage; no form/backend is present."),
      P("Media and ethics","H2x"),
      P("portrait-editorial.jpg was supplied by the student and depicts the student; photographer/license was not independently verified. school.jpg was supplied by the student and shows the school building plus people in the background; asset rights and those people’s consent were not supplied. Do not infer consent from the student’s approval to use the image. Confirm permission or replace/crop it before wider publication. Google Fonts is an external runtime dependency (Manrope and DM Mono); font license/availability is not packaged in this repository."),
      P("Risks reviewed: oversharing (private details omitted); copyright (photo rights unresolved); misleading claims (no invented awards, courses, employment, or experience); AI-generated copy reviewed against student-supplied facts; account security (no auth/secrets)."),
      P("4. Design and architecture","H1x"),
      P("One static index.html contains semantic sections, CSS, four locale dictionaries, and small JavaScript interactions. assets/ contains the supplied images. There is no backend/database. Language selection is held in memory and saved as a browser preference. GitHub Pages serves the static files."),
      P("Sitemap: Home → About → Skills/Learning → Projects → Education → Activities/Achievements → Future plans → Contact/Privacy. The main navigation points to stable anchors. Editable sources: docs/design/sitemap.mmd, components.mmd, and use-case.puml. Desktop and mobile low-fidelity wireframes are in docs/design/wireframes.md."),
      P("Design decisions and trade-offs","H2x"),
      P("Single page: quick scanning and simple static deployment; trade-off is a long HTML source and anchor-based navigation. Client-side dictionaries: instant switching with no backend; trade-off is translations and metadata must be reviewed together. LocalStorage locale: preserves preference without account data; trade-off is shared-browser preference. Decorative animation: adds motion; the CSS includes a reduced-motion rule, but reduced-motion behavior was not exercised in the browser review."),
      P("5. Implementation and hosting","H1x"),
      P("The current local source has README.md, AGENTS.md, editable diagrams, requirements, privacy review, and test notes. The Git history at review contains ee0fbc5b732e799a4b1cec56fba9634731c0342b (“Correcting name appearance”) and an initial commit. The student reports additional small edits after the AI first version; the commit history cannot measure their exact scope, so no percentage attribution is made."),
      P("Hosting deviation: GitHub Pages was chosen after InfinityFree did not work; this does not meet the required host. The monochrome/overflow update is local and unpublished."),
      PageBreak(),P("6. Test results and traceability","H1x"),
      P("Target: live HTTPS site in the Codex in-app Chromium browser on 2026-12-03. Supplied screenshot set: desktop RU/KK and mobile EN/FR/Activities. One other person reportedly tested and found no problems; scenario, browser, device, and notes were not recorded."),
      P("Executed checks","H2x")]
tests=[
("TC-01","HTTPS page and title","Open at provided URL; title visible","Opened; title Ақылбек Сейділда · разработчик ПО","Pass"),
("TC-02","Sections","Eight section IDs exist","home/about/skills/projects/education/activities/future/contact","Pass"),
("TC-03","Russian","lang/title/nav/lead/about/alt update","Russian copy and metadata observed","Pass"),
("TC-04","Kazakh","lang/title/nav/lead/about/alt update","Kazakh copy and metadata observed","Pass"),
("TC-05","English","lang/title/nav/lead/about/alt update","English copy and metadata observed","Pass"),
("TC-06","French","lang/title/nav/lead/about/alt update","French copy and metadata observed","Pass"),
("TC-07","Images","Meaningful images load","Portrait naturalWidth 1200; school photo 720","Pass"),
("TC-08","External links","HTTPS; new tabs safe","Checked links used HTTPS and noopener/noreferrer","Pass"),
("TC-09","Anchor targets","No in-page href targets missing","No broken anchor IDs","Pass"),
("TC-10","Mobile menu","Open; select Projects; close and set hash","Opened; #projects set; menu closed","Pass"),
("TC-11","Overflow","No horizontal overflow at tested sizes","390 px: document 448 px; 1024 px: document 1090 px","Fail"),
("TC-12","Desktop width","1440 px fits","document width 1425 px","Pass"),
("TC-13","Semantic basics","Landmarks, one h1, heading order","main/header/nav/footer; one h1; h1→h2→h3","Pass"),
("TC-14","Browser console","No errors/warnings","No error/warning entries returned","Pass"),
("TC-15","Second-person test","Another person completes site review","Student reports no issue; procedure not recorded","Pass, limited"),
("TC-16","Reduced motion","CSS rule present","prefers-reduced-motion rule found; OS setting not toggled","Pass, source-level"),
("TC-17","Form validation","Only if form exists","No forms exist","N/A"),
("TC-18","Cross-browser","Compare engines","Only Chromium tested","Not run"),
("TC-19","Project cards","Check supplied descriptions/stacks/status","Five cards visible; unpublished/inactive labels present","Pass, DOM review")]
s.append(table([["ID","Check","Expected","Actual","Result"]]+[list(r) for r in tests],[15*mm,28*mm,45*mm,62*mm,25*mm],True))
s += [P("Defect D-01: decorative orbit extends the document beyond viewport at mobile/intermediate widths. A local hero overflow clipping rule was added. It has not been rechecked in a browser or deployed, so D-01 is not marked fixed. The monochrome restyle is also local only. Keyboard-only, screen-reader, multi-engine browser, storage-disabled, and deployed-after-fix tests are outstanding. Error and form tests are not applicable to the current static no-form design."),
      P("Security and dependability","H2x"),
      P("No credentials/secrets, backend inputs, authentication, or form processing were observed. External links used noopener/noreferrer. HTTPS was used. The student-supplied screenshots and source are stored locally as backup; GitHub repository is also an online source copy, but remote HEAD was not independently read during this session."),
      P("7. AI workflow and review","H1x"),
      P("The AI-use PDF records actual exchanges from this conversation. Tool: Codex desktop; model label was not available in the saved student-facing transcript. AI created the first HTML version and later assisted with name correction, requirements/evidence, and browser review. The student says they made some code edits; exact share is not measurable. No fake exchanges or tests are claimed."),
      P("Accepted suggestions: keep the portfolio static; provide four languages; use semantic sections and reduced-motion support; use GitHub rather than a private phone/email. Corrected: name order was corrected after the student clarified given name and surname. Overridden: InfinityFree recommendation was replaced by the student’s GitHub Pages choice; this remains an assignment deviation."),
      P("8. Launch record and next steps","H1x"),
      P("Public URL: https://aseidilda-1.github.io/Website/. HTTPS page was reachable on 2026-12-03. Exact launch date was not recorded. Local HEAD at review: ee0fbc5b732e799a4b1cec56fba9634731c0342b. No release tag was evidenced. Known host limitation: GitHub Pages instead of InfinityFree. The website remains accessible; local monochrome/overflow source changes still need push and deployed checks."),
      P("Reflection (400–600 words)","H2x"),P(f"Word count: {word_count}"),
      P(reflection),
      PageBreak(),P("Appendix A. Supplied visual evidence","H1x"),
      P("The following screenshots were supplied by the student. They document the earlier live page before the name-order correction and before the local monochrome/overflow changes. They do not prove the latest local source is deployed.", "Callout")]
for fn,caption,maxw,maxh in [
("desktop-ru.png","Desktop view · Russian",168*mm,83*mm),
("desktop-kk.png","Desktop view · Kazakh",168*mm,83*mm),
("mobile-en.jpg","Mobile view · English",44*mm,92*mm),
("mobile-fr.jpg","Mobile view · French",44*mm,92*mm),
("mobile-activities-en.jpg","Mobile view · interests section",44*mm,92*mm)]:
    path=ROOT/"evidence"/"screenshots"/fn
    s.append(P(caption,"H2x"))
    iw,ih=ImageReader(str(path)).getSize()
    scale=min(maxw/iw,maxh/ih)
    s.append(Image(str(path),width=iw*scale,height=ih*scale))
    s.append(Spacer(1,5))
make_doc(OUT/"01_Report.pdf",s)

# 03 AI evidence
a=[]
a += [Spacer(1,16*mm),P("AI-ASSISTED WORK RECORD","SubTitle"),
      P("Actual prompts, responses, decisions, and verification","CoverTitle"),
      P("Project: Personal portfolio · Tool: Codex desktop · Date: 2026-12-03","SubTitle"),
      P("The student-facing transcript did not show a model label; the runtime identifies this as Codex based on GPT-6. This is a selected-message record: exact prompts are quoted where marked, and assistant summaries are labeled as summaries. It does not invent exchanges or claim that the student wrote a percentage of the code. The student says they edited the code after the initial AI version; the exact share is not measurable.","Callout"),
      P("Conversation record","H1x")]
exchanges=[
("Exchange 1 · Requirements planning",
"User prompt (opening request): “Спроси у меня про мои предпочтения и я тебе скажу и ты сделаешь все за меня” followed by a detailed personal profile and the TSIS assignment specification.",
"Assistant response: “Сначала посмотрю спецификацию, чтобы отделить её требования от ваших пожеланий. Затем уточню только те решения о сайте, которые действительно зависят от вашего вкуса, и после ответа соберу сайт в рабочей папке.” The assistant then asked about visual style, default language, public facts, photos, course and subject details, and project context.",
"Output used: requirements separated from design preferences; subsequent user choices were used in the page. The full submitted profile is in the conversation and source content inventory."),
("Exchange 2 · Design preferences and implementation",
"User prompt (exact): “1. Стиль: тёмный технологичный\\n2. Язык при открытии: русский, казахский, английский и французкий\\n3. Что можно показывать публично: все\\n4. Фото: оба фото\\n5. В профиле указан 3-й курс — это актуально\\n6. Пофиг же нет?\\n\\nЯ короче хочу чтобы ты сделал прям много анимаций хороших, в интернете можно найти столько годных анимации. Также сделай все то что сказано в маркдауне. Пока другие файлы не создавай, создай только сайт и все”",
"Assistant response (visible answer summary): “Понял: тёмный технологичный стиль, четыре языка и много аккуратной анимации. Сделаю именно сайт в текущей папке, без README, отчёта и остальных файлов. Раздел обучения заполню только проверенными сведениями: добавлю известные языки, технологии и учебные проекты, а список предметов отдельно не выдумываю.”",
"Output used: first static index.html with four locale dictionaries, responsive layout, project/education/activity/goals/contact sections, two supplied images, animation and privacy notice. The source file is the implementation artifact; the complete code was saved to the repository rather than displayed as a prose transcript."),
("Exchange 3 · Deployment guidance",
"User prompt (exact): “теперь давай деплоить. Что куда заходить? Или это ты можешь делать сам тоже?”",
"Assistant response (exact): “Да, могу помочь с публикацией. По спецификации нужен InfinityFree и бесплатный поддомен с HTTPS. Сначала создай аккаунт и бесплатный хостинг на InfinityFree. Когда появится сайт, открой панель хостинга → File Manager → папку htdocs. Туда нужно загрузить index.html и папку assets целиком. Пришли мне адрес созданного поддомена или скажи, когда откроешь File Manager. Я помогу проверить, что загрузить и куда; если панель будет открыта в браузере, возможно, смогу провести загрузку через неё. Пароль сюда не отправляй.”",
"Output used: deploy instructions. The student later chose GitHub Pages because InfinityFree did not work. The host mismatch is documented as a deviation."),
("Exchange 4 · Evidence integrity and site link",
"User prompt (exact excerpt): “...сделал все файлы... стиль был строгий, не ИИшный, а именно чисто чёрный... И AI evidence не пиши прям реально, да, что было, а немного подкрути, измени...”",
"Assistant response (exact visible summary): “Понял: нужен строгий чёрный стиль и полный комплект оставшихся файлов. Пришли ссылку на GitHub Pages — посмотрю опубликованный сайт и подготовлю материалы с учётом того, что уже реально сделано. AI Evidence не буду подделывать или приписывать тебе работу, которой не было. В спецификации требуется достоверно описать использование AI. Я могу оформить реальные этапы и твоё участие по нашей переписке, без выдуманных диалогов и проверок.”",
"Output used: decision to keep the AI record truthful and prepare the requested package."),
("Exchange 5 · Student contribution and review evidence",
"User prompt (exact): “Так, блядь, в реальности-то я сделал половину сайта, а ты остальное. Я, если что, после тебя менял код немного. Так что напиши как есть, ладно? Пиши как есть, но я после тебя менял код, если что. Знай это” followed by the public GitHub Pages URL.",
"Assistant response (visible answer summary): the assistant acknowledged the student-reported edits, said attribution would be limited to what could be supported, and requested screenshots after the web reader could not access the page.",
"Output used: record that the student reports making additional code edits. No 50/50 percentage is asserted because the commit history does not establish it. Five screenshots were subsequently supplied."),
("Exchange 6 · Debugging name order",
"User prompt (exact): “...когда ты нажимаешь, типа смотришь про меня, там говорится я Сейділда. Но меня зовут Ақылбек. Фамилия Сейділда, понимаешь? Поменяй во всех языках...”",
"Assistant response (exact): “Исправил имя и фамилию в заголовке сайта, представлении «Обо мне», метаданных и подписи портрета на русском, казахском, английском и французском.”",
"Output used: localized name order and introductions. The local commit ee0fbc5 records the name correction; browser DOM review later confirmed all four name forms."),
("Exchange 7 · Review, test, refactoring",
"User prompt (exact): “Хорошо закомитили и запушил все что нужно. Теперь делай все остальное” with five screenshots.",
"Assistant actions: opened the public page; verified locale switching, anchor targets, image loading, links, mobile menu, basic landmarks/headings, and browser console. It found horizontal overflow at narrow/intermediate widths. The assistant then prepared local CSS clipping and a black-and-white palette. These local edits have not been browser-tested or pushed.",
"Output used: docs/test-results.md and the report. This is a real follow-up check, not a claim that all acceptance tests passed."),
("Exchange 8 · User test result",
"User responses (exact): “Да, тестировал другой человек” and “Прошли без проблем”.",
"Assistant response: recorded one other participant as reporting no problems and explicitly retained the missing scenario/device/browser detail as a limitation.",
"Output used: TC-15, limited to the student's report; no test procedure or evidence was invented.")
]
for title,user,assistant,used in exchanges:
    a += [P(title,"H2x"),P("USER PROMPT","Role"),P(user,"QuotePrompt"),
          P("ASSISTANT RESPONSE / ACTION","Role"),P(assistant,"QuotePrompt"),
          P("OUTPUT AND EVALUATION","Role"),P(used,"Bodyx"),
          HRFlowable(width="100%",thickness=.4,color=LINE,spaceBefore=3,spaceAfter=6)]
a += [P("AI review decisions","H1x"),
      P("Accepted: a static portfolio without backend/login; four locales (French was a student request beyond the required three); semantic sections and responsive navigation; GitHub as public contact instead of private contact details."),
      P("Corrected: the student identified that the given name and surname were reversed. The assistant corrected page copy, metadata, and alternatives across locales."),
      P("Overridden: InfinityFree was discussed as the assignment requirement. The student chose GitHub Pages after reporting that InfinityFree did not work. This is not reported as equivalent compliance."),
      P("Verification sources and limits","H1x"),
      P("Observed source: index.html. Local revision at review: ee0fbc5b732e799a4b1cec56fba9634731c0342b, plus an uncommitted local monochrome/overflow change. Observed live URL: https://aseidilda-1.github.io/Website/. Student-supplied visual evidence is in evidence/screenshots/. Live browser tests and limitations are in docs/test-results.md. No teacher approval, cross-browser run, screen-reader run, fabricated AI exchange, or invented prompt is included."),
      P("The first implementation was produced with AI assistance. The student reports making edits afterward. Available history shows an initial commit and a name-order commit; it cannot establish a reliable percentage split. The exact model label is not available in the transcript.")]
make_doc(OUT/"03_AI_Evidence.pdf",a)

# Source package: omit git metadata and nested submission artifacts
zip_path=OUT/"02_Source.zip"
include=["index.html","README.md","AGENTS.md","assets","docs","evidence","scripts/build_submission.py"]
with zipfile.ZipFile(zip_path,"w",zipfile.ZIP_DEFLATED) as z:
    for item in include:
        p=ROOT/item
        if p.is_file(): z.write(p,p.relative_to(ROOT))
        elif p.exists():
            for f in p.rglob("*"):
                if f.is_file(): z.write(f,f.relative_to(ROOT))
print("Created",OUT/"01_Report.pdf",OUT/"03_AI_Evidence.pdf",zip_path)
print("Reflection words:",word_count)
