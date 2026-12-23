---
name: Raevfolio
description: Actual applications, analysis, and smaller experiments in an ordered exhibition.
colors:
  canvas: "#edf2f5"
  paper: "#ffffff"
  ink: "#102c3a"
  muted: "#4e6570"
  rule: "#b2c4cc"
  action: "#1b566a"
  action-ink: "#ffffff"
  frame: "#d7e4eb"
  wash: "#e0ebf0"
  focus: "#805000"
  honey: "#e4b66a"
  dark-canvas: "#171b1e"
  dark-paper: "#242b2f"
  dark-ink: "#eef4f6"
  dark-muted: "#b3c2ca"
  dark-rule: "#5b6b73"
  dark-action: "#b4d7e4"
  dark-action-ink: "#102c3a"
  dark-frame: "#28363d"
  dark-wash: "#253138"
  dark-focus: "#e4b66a"
typography:
  display:
    fontFamily: "'Barlow Condensed', sans-serif"
    fontSize: "clamp(54px,6.5vw,88px)"
    fontWeight: 600
    lineHeight: 1
    letterSpacing: "-.015em"
  introduction:
    fontFamily: "'Barlow Condensed', sans-serif"
    fontSize: "clamp(52px,5.1vw,74px)"
    fontWeight: 600
    lineHeight: 1
    letterSpacing: "-.02em"
  body:
    fontFamily: "'Public Sans', sans-serif"
    fontSize: "16px"
    fontWeight: 400
    lineHeight: 1.65
  project-description:
    fontFamily: "'Public Sans', sans-serif"
    fontSize: "20px"
    lineHeight: 1.55
  action:
    fontFamily: "'Public Sans', sans-serif"
    fontSize: "14px"
    fontWeight: 600
rounded:
  control: "6px"
  action: "7px"
  capture: "8px"
  frame: "16px"
spacing:
  feature-separation: "6rem"
  frame-padding: "1.5rem"
  notes-gap: "4rem"
components:
  solid-link:
    backgroundColor: "{colors.action}"
    textColor: "{colors.action-ink}"
    rounded: "{rounded.action}"
    padding: ".6rem 1.1rem"
  search:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.ink}"
    rounded: "{rounded.control}"
    padding: ".5rem .75rem"
  screenshot-frame:
    backgroundColor: "{colors.frame}"
    rounded: "{rounded.frame}"
    padding: "{spacing.frame-padding}"
---

# Design System: Raevfolio

## Overview

**Creative North Star: "Application Exhibition"**

Real application screens carry the visual identity. A cool daylight canvas, dark ink, and condensed project titles give each build room to be examined. Readable prose explains purpose, tools, approach, and limits beside the work.

The ordered exhibition leads from complete applications to smaller prototypes; its numbering is editorial presentation, never a benchmark score. The separate project index makes the full collection searchable, while About stays factual. This is a code-led replacement; the concept engine was unavailable and no seeded catalog world is claimed.

**Key Characteristics:**
- Actual interface captures at generous scale.
- Left-aligned condensed headings with readable sans-serif prose.
- Quiet rules, tonal frames, and direct application or source links.
- Complete static content with optional interactive enhancements.

## Colors

Cool mist and ink establish the common ground; screenshots retain each application's own colors.

### Primary
- **Deep Teal** (`action`): application and contact actions, links, and selected filters. Dark mode uses pale blue against charcoal.
- **Honey** (`honey`): text selection and the dark-theme focus outline. Light-theme keyboard focus uses `focus` for contrast.

### Neutral
- **Mist / Paper / Ink** (`canvas`, `paper`, `ink`): page ground, input surfaces, and primary text.
- **Slate / Rule / Frame / Wash** (`muted`, `rule`, `frame`, `wash`): supporting copy, dividers, screenshot surrounds, and quiet panels.
- The `dark-*` tokens replace the corresponding roles under `html[data-theme='dark']`; they are a complete neutral-charcoal theme, not a recoloring of the application screenshots.
- Project-specific frames remain `#e1dfcd` for Market Cartridge and `#e8d4c0` for the bakery. Their captions retain matching dark colors in both themes. The Superstore evidence panel stays `#183e50` with `#f2f7f9` text. The footer stays ink with mist text and `#c5d8df` supporting copy.

## Typography

**Display / Body Fonts:** Barlow Condensed 600 and Public Sans, each with a sans-serif fallback. Font files are embedded in CSS; their licenses are retained in the project. There is no modular type scale.

### Hierarchy
- **Display:** featured project titles use the frontmatter display role; mobile titles become 48px.
- **Introduction:** the Work title uses the introduction role; mobile is 54px. Page titles use `clamp(48px,5.5vw,80px)` and About's name uses `clamp(72px,8vw,112px)`.
- **Title:** smaller projects use 34px, index entries 36px; mobile becomes 30px and 32px respectively.
- **Body:** Public Sans 400, with a general 70ch maximum paragraph measure. Featured descriptions use 47ch; supporting metadata is 12–14px.
- **Action:** Public Sans 600, generally 14px, with 44px minimum interaction heights. Numerical positions and evidence tables use tabular numerals.

## Layout

The header and main content share `min(1280px, calc(100% - 5rem))`. Two-column introductions and project notes use generous gaps; broad 16:9 application captures dominate the showcase. Three featured applications lead, followed by the analysis panel and divided rows for smaller work. The index is an ordered row layout, not a repeated card grid.

At 1050px and below, outer space becomes 1.5rem per side, most two-column gaps become 2.25rem, the search tools stack, and index actions move below their text. At 680px and below, outer space becomes 1rem, navigation wraps onto its own row, prose sections stack, screenshots have .65rem padding, and index thumbnails are hidden. Featured sections separate by 3.5rem on mobile. At 390px and below, featured headings and actions stack. No sticky header is used.

## Elevation & Depth

Mostly flat tonal layering and 1px rules keep attention on the interfaces. **Shadow Vocabulary:** `0 10px 28px #102c3a1a` appears only on application screenshots. Do not extend that shadow to navigation, project rows, or controls.

## Shapes

Controls have 5–7px corners, captures 8px, and large screenshot frames 16px. Mobile frames reduce to 10px and captures to 5px. Evidence and empty-state panels use 12px; the About links panel uses 14px. Project rows are separated by straight rules.

## Components

- **Navigation:** a compact name and role, three direct page links, and an optional theme control. The current page has an underline; navigation links keep 44px minimum height. The theme button is transparent with a 1px rule, 6px corners, and a wash hover fill; its visible text supplies the accessible name.
- **Actions:** solid teal links with contrasting text and 7px corners identify the first featured action and contact routes. Remaining project links are text actions. Hover underlines links; all keyboard targets receive a 3px focus outline with 5px offset. No disabled or error variants are implemented.
- **Screenshot exhibition:** real 16:9 captures inside tonal frames, linked directly to the live project, with factual captions. Touchline's Overview and Team analysis buttons switch image, alt text, caption, and `aria-pressed`; selection uses the theme action and action-ink colors. Inactive view buttons use ink text and muted borders; the Touchline caption uses the muted text role. Screenshots and their states are recorded in `assets/provenance.json`; no generated imagery is used.
- **Native disclosure:** `details` and `summary` expose approach, limitations, and source status. A small plus becomes a minus when open. The disclosure remains functional without JavaScript.
- **Project index:** ordered rows preserve the showcase order. Category buttons use an underline for selection; a labeled search field filters all entered terms together with the category. A polite count reports results, an empty panel offers recovery, and reset restores the collection. Hash navigation clears filters to reveal the destination.
- **Evidence panel:** a compact, captioned table reports source-backed analysis figures with tabular numerals. It is specific evidence, not a generic metrics component.

JavaScript reveals theme, view-switch, and filter controls only after initialization. Without it, every project, normal link, native disclosure, and default Touchline capture remains available in the light theme. Theme storage failures are caught; toggling still works in memory. Reduced-motion preference disables smooth scrolling. These are implementation facts, not a claim of a comprehensive accessibility audit.

## Do's and Don'ts

### Do:
- **Do** lead with actual application captures and keep their provenance and snapshot captions accurate.
- **Do** use Barlow Condensed 600 for headings and Public Sans for prose and controls.
- **Do** preserve the editorial order across Work and Project index.
- **Do** retain visible focus, native disclosures, and complete content without JavaScript.

### Don't:
- **Don't** replace work with a promotional slogan, fabricated interface, or generic metric cards.
- **Don't** turn editorial positions into scores or imply that captured forecasts promise future results.
- **Don't** publish private source links or invent demonstrations and accuracy claims.
- **Don't** add decorative shadows or image-generated artwork to establish the site's identity.
