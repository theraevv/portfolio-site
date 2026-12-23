---
name: Raevfolio
description: A warm portrait introduction to real data, machine learning, and application work.
colors:
  canvas: "#0c0c0c"
  paper: "#191715"
  ink: "#f7f5f1"
  muted: "#b9b4b0"
  rule: "#48413c"
  action: "#ff9b63"
  action-ink: "#21120b"
  frame: "#1b1917"
  wash: "#1b1816"
  focus: "#ffc09c"
  hero-white: "#fff9f4"
  tool-ground: "#141414"
  light-canvas: "#f2ece6"
  light-paper: "#fffaf5"
  light-ink: "#241714"
  light-muted: "#6b5142"
  light-rule: "#b6a08e"
  light-action: "#a33712"
  light-action-ink: "#ffffff"
  light-frame: "#dfd1c5"
  light-wash: "#e8ddd3"
  light-focus: "#8c2c0c"
typography:
  display:
    fontFamily: "'Public Sans', sans-serif"
    fontSize: "clamp(58px,7vw,96px)"
    fontWeight: 750
    lineHeight: .98
    letterSpacing: "-.04em"
  project-title:
    fontFamily: "'Public Sans', sans-serif"
    fontSize: "clamp(40px,4.5vw,60px)"
    fontWeight: 700
    lineHeight: 1
    letterSpacing: "-.03em"
  body:
    fontFamily: "'Public Sans', sans-serif"
    fontSize: "16px"
    fontWeight: 400
    lineHeight: 1.65
  project-description:
    fontFamily: "'Public Sans', sans-serif"
    fontSize: "18px"
    lineHeight: 1.55
  action:
    fontFamily: "'Public Sans', sans-serif"
    fontSize: "14px"
    fontWeight: 600
rounded:
  pill: "999px"
  frame: "24px"
  capture: "13px"
  search: "6px"
spacing:
  feature-separation: "5rem"
  frame-padding: "1.1rem"
  content-inset: "3.25rem"
components:
  solid-link:
    backgroundColor: "{colors.action}"
    textColor: "{colors.action-ink}"
    rounded: "{rounded.pill}"
    padding: ".6rem 1.1rem"
  header-contact:
    backgroundColor: "{colors.hero-white}"
    textColor: "#251810"
    rounded: "{rounded.pill}"
    padding: ".35rem .4rem .35rem 1rem"
  search:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.ink}"
    rounded: "{rounded.search}"
    padding: ".5rem .75rem"
  screenshot-frame:
    backgroundColor: "{colors.frame}"
    rounded: "{rounded.frame}"
    padding: "{spacing.frame-padding}"
---

# Design System: Raevfolio

## Overview

**Creative North Star: "Warm Portrait Portfolio"**

The user-pinned orange and burgundy reference sets the visual direction: a warm photographic introduction, oversized white type, generous rounded lower corners, and a dark project collection. Raev's own monochrome portrait supplies the identity. The greeting and Data & AI Professional title sit to the left, the portrait occupies the center, and a factual application-development statement sits to the right.

The transparent portrait derivative comes from background extraction of the supplied photograph, preserving the requested identity, pose, hairstyle, and clothing. CSS supplies the warmth, contrast, blend, and lower-edge mask. Real application screenshots carry the project evidence below the introduction. The technology strip names actual repository tools rather than implying client relationships. This explicit reference replacement supersedes the earlier exhibition direction; no catalog seed or automated composition gate is claimed.

**Key Characteristics:**
- Warm orange-to-burgundy photographic hero with large white Public Sans type.
- A personal portrait, rounded section edges, pill actions, and dark tonal surfaces.
- Real application captures and an ordered twelve-project collection.
- Static content and native disclosures with progressive interactive controls.

## Colors

Warm orange highlights sit on charcoal and stone; the hero keeps its orange/burgundy photographic treatment in both themes.

### Primary
- **Warm Orange** (`action`): project links, solid contact actions, and selected capture controls; `action-ink` supplies the paired label color.
- **Peach Focus** (`focus`): a 3px keyboard outline with 5px offset. Home header controls and hero links use `#fff9f4` outlines against the warm hero in either theme. The same peach value is the selection background (`--honey`).
- **Hero White** (`hero-white`): white hero/header copy and the contact-pill surface. The pill's arrow circle is `#bd4518` with white strokes.

### Neutral
- **Charcoal / Warm Paper / Soft White** (`canvas`, `paper`, `ink`): default page ground, input surface, and reading text.
- **Stone / Warm Rule / Frame / Wash** (`muted`, `rule`, `frame`, `wash`): quiet copy, straight dividers, screenshot surrounds, and supporting panels.
- **Tool Ground** (`tool-ground`): the technology strip. The footer is `#141110` with soft-white copy; evidence uses `#241b17`, `#ddc7ba` supporting text, and `#725a4a` rules.
- The complete `light-*` roles apply under `html[data-theme='light']`. Default HTML and initialization use dark. The fixed hero, strip, evidence panel, and footer keep their warm dark composition.
- The body uses `var(--canvas)` with no exterior orange frame. The hero combines `radial-gradient(ellipse at 38% 10%,#f25a22 0%,transparent 58%)` with `linear-gradient(110deg,#a83218 0%,#d4421d 38%,#711821 74%,#1d1014 100%)`. These gradients implement the supplied reference.

## Typography

**Display / Body / Label Fonts:** Public Sans with a sans-serif fallback is the sole embedded active family. The variable font is embedded in CSS, with its license retained. There is no modular type scale or separate mono face.

### Hierarchy
- **Display:** the hero uses the frontmatter display role, weight 750 and tight tracking. At 1100px and below it becomes 8vw; at 760px and below it uses `clamp(46px,10.8vw,76px)`, and at 390px it is 46px.
- **Project title:** featured applications use the frontmatter project-title role; mobile is 38px. Analysis uses `clamp(34px,3.8vw,50px)`, 700, 1.05 line height.
- **Title:** smaller projects use 26px/650; index titles 29px/650. At 760px these become 24px and 26px. Story headings use `clamp(30px,3.5vw,48px)` with 1.12 line height.
- **Body:** 16px/1.65 with a general 70ch maximum paragraph measure. Featured descriptions use 18px/1.55 and 47ch, reducing to 17px at 760px. Metadata is generally 12–14px.
- **Label / action:** project actions are 14px/600, navigation 13px, header contact 12px/650. Numerical positions and tables use tabular numerals.

## Layout

The shell spans the full viewport width with zero exterior margins at every breakpoint. Home's main spans that shell; project content uses 3.25rem horizontal insets. The home header is positioned within the hero, not sticky. Subpage main and header use `calc(100% - 5rem)` inside the shell.

The desktop hero has a 760px minimum height. Copy starts 250px down with a 3.25rem left inset; the portrait is bottom-aligned at 54% left, 50% width and 86% height. A 250px statement column sits at 48% top and 3.25rem from the right. Four disciplines align along the bottom. The tool strip has an introduction plus four technology columns; the story uses two columns, a 5rem gap and 7rem vertical padding.

At 1100px, major content insets become 2rem, header/subpage widths use 3rem subtraction, and the portrait becomes 55% wide at 55% left. At 760px the shell stays flush with the viewport, the hero is at least 860px tall, and its title starts at 170px. The portrait moves to 68% left, 84% width, 69% height, and 56px above the bottom. The supporting statement is left-aligned above the two-column disciplines. Tools become two columns, the story stacks, and work insets become 1.25rem. At 390px the shell stays flush with the viewport, the title becomes 46px, and the portrait becomes 98% wide at 73% left.

Inherited structural breakpoints remain meaningful: at 1050px project tools stack and index actions move below their copy; at 680px prose and project-note grids stack and index thumbnails hide. Ordered index rows replace a repeated card grid. Captures use 16:9 aspect ratios. Featured sections separate by 5rem, reducing to 3.5rem at 680px. Preserve readable source/detail content at all sizes.

## Elevation & Depth

Tonal surfaces, straight 1px rules, photographic overlap, and large rounded edges supply depth. **Shadow Vocabulary:** linked application captures explicitly use `box-shadow:none`; no ornamental box-shadow system is active.

The portrait's `mix-blend-mode:multiply`, `filter:contrast(1.12) brightness(.88)`, and `mask-image:linear-gradient(#000 0%,#000 92%,transparent 100%)` are CSS presentation effects. A hero overlay uses `linear-gradient(180deg,#240a0d70 0%,transparent 27%,#16080b55 100%)`. The PNG retains transparent alpha; these effects do not alter the original photo.

## Shapes

The hero rounds only its lower corners at 64px, reducing to 36px at 760px. The strip's lower corners are 56px, reducing to 32px. Contact actions and capture choices use 999px pills; the header arrow sits inside a circular 32px disc (28px on mobile). Screenshot frames use 24px corners and 13px inner captures, reducing to 16px and 9px at 760px. Evidence uses 24px, then 18px; footer upper corners use 40px, then 28px. Search keeps 6px corners and project rows retain straight dividers.

## Components

- **Portrait hero:** layered, personal, and factual. The supplied portrait sits behind the title and statement with a descriptive image alternative and high fetch priority. Preserve the face's clear space and the four genuine work disciplines.
- **Navigation and contact:** compact name, three direct links, an outlined-by-underline current page, cream contact pill with an inline SVG arrow, and a text theme control. Links provide at least 44px interaction height. Theme hover stays transparent; on Home its text remains `#fff9f4` in both themes. Home header controls and hero links keep white focus outlines. On small screens navigation wraps below the name/contact line.
- **Project actions:** orange solid pills for the first featured action and contact routes; ordinary text links for remaining actions. Solid contact links have 46px minimum height and .6rem 1.1rem padding. Hover thickens link underlines; keyboard focus uses the global peach outline. No separate error, disabled, or custom active variant exists.
- **Screenshot frame and preview:** genuine captures sit in tonal rounded frames with factual captions. Touchline's Overview and Team analysis pills update image source, alt text, caption, and `aria-pressed`. Selection uses action/action-ink; unselected pills use muted borders. Capture origins and states, plus portrait extraction, are recorded in `assets/provenance.json` and portrait metadata.
- **Native project disclosure:** a 44px minimum-height `summary` opens approach, limitations, and source status. The plus becomes a minus when open. Ink-colored summary text and native `details` behavior remain functional without JavaScript.
- **Project index:** category buttons select with a 2px action-colored underline; a labeled paper-surface search field has a rule border. Search terms combine with category filtering, a polite count reports matches, and a wash panel explains no results. Reset restores the collection and focuses search. Hash navigation clears filters to reveal the target.
- **Tool strip and evidence:** Python, scikit-learn, FastAPI, and Next.js represent actual project technologies. The captioned Superstore table is source-backed analysis evidence; it is not a reusable promotional metric card.

Theme, preview switching, and filters are revealed only after initialization. Without JavaScript, all projects, links, default capture, native disclosures, and the default dark theme remain available. The optional theme uses `raev-portfolio-theme`; storage exceptions are caught and toggling works in memory. The skip link appears on focus, target projects receive a 2px focus-color outline, and reduced-motion preference disables smooth scrolling. These are observed implementation features, not a comprehensive accessibility certification.

## Do's and Don'ts

### Do:
- **Do** use the supplied portrait derivative and retain its provenance alongside real application captures.
- **Do** use Public Sans for every active type role and preserve the large white hero title.
- **Do** preserve the twelve-project order and factual tools, source status, captions, and limitations.
- **Do** retain visible keyboard focus, native disclosures, descriptive image alternatives, and complete content without JavaScript.

### Don't:
- **Don't** invent client logos, testimonials, service claims, accuracy figures, or private source links.
- **Don't** replace Raev's portrait with a stock or invented person or treat the CSS blend as an edit to the raw photograph.
- **Don't** restore the superseded cool default palette or a second active display family.
- **Don't** add ornamental card shadows, fabricated component variants, or synthetic palette ramps.

The current hero portrait uses `assets/raev-portrait-motion-strong.png`: a strong static sideways motion-blur treatment obscuring facial detail and confined to the head, with sharp clothing and body. CSS still provides the warm blend and lower fade. The unblurred cutout is retained as the source. This is a photograph treatment rather than automatic UI motion.


## Contact navigation

Every “Get in touch” action links to `about.html#contact`. The About contact section supplies direct email and LinkedIn links. With JavaScript, a cross-page contact click loads About at its top using a temporary `contact=1` query, replaces that query with `#contact`, and scrolls to the section after the page and embedded font are ready. Same-page clicks scroll directly. Focus moves to the contact section with `preventScroll` before the scroll, preserving the reading position for keyboard users. Native links remain functional without JavaScript and modified clicks keep their browser behavior.

The only new motion is this user-triggered navigation scroll, which explains the location of contact options on About. It uses native browser smooth scrolling with no animation library or ongoing effects. Reduced motion uses an immediate jump. The URL ends at `about.html#contact` without a temporary query. The section uses a two-column rule-separated layout and stacks below 680px. Its focus indicator underlines the heading in the focus color rather than framing the whole section.
