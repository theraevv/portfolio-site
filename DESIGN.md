---
name: Raevfolio
description: A reference-led pixel portfolio for data, machine learning, and web projects.
colors:
  bg: "#181818"
  surface: "#232323"
  surface-2: "#303030"
  line: "#888888"
  text: "#ffffff"
  muted: "#ffffff"
  accent: "#c0a8ff"
  accent-2: "#ff92d1"
  button-text: "#171025"
  light-bg: "#e0d6bf"
  light-surface: "#ece4d3"
  light-surface-2: "#d5c7ac"
  light-line: "#88795f"
  light-text: "#ffffff"
  light-muted: "#ffffff"
  light-accent: "#391dc4"
  light-accent-2: "#79224c"
  light-button-text: "#ffffff"
  hero-action-bg: "#fa4eb2"
  hero-action-text: "#26116b"
typography:
  display:
    fontFamily: "'Pixelify Sans', monospace"
    fontSize: "clamp(64px,10.6vw,152px)"
    fontWeight: 500
    lineHeight: 0.9
    letterSpacing: "-.035em"
  subtitle:
    fontFamily: "'Pixelify Sans', monospace"
    fontSize: "clamp(32px,5.6vw,80px)"
    fontWeight: 500
    lineHeight: 1.05
    letterSpacing: "-.02em"
  page-title:
    fontFamily: "'Pixelify Sans', monospace"
    fontSize: "clamp(50px,7vw,96px)"
    fontWeight: 500
    lineHeight: 1.05
    letterSpacing: "-.025em"
  project-title:
    fontFamily: "'Pixelify Sans', monospace"
    fontSize: "clamp(30px,3vw,40px)"
    fontWeight: 500
    lineHeight: 1.1
  body:
    fontFamily: "'VT323', monospace"
    fontSize: "25px"
    fontWeight: 400
    lineHeight: 1.35
  label:
    fontFamily: "'VT323', monospace"
    fontSize: "22px"
rounded:
  input: "0"
spacing:
  section: "clamp(3rem,7vw,6rem)"
  container-gutter: "3rem"
  mobile-container-gutter: "2rem"
  grid-gap: "2rem"
components:
  button-primary:
    backgroundColor: "{colors.accent}"
    textColor: "{colors.button-text}"
    padding: ".85rem 1.5rem"
    typography: "25px/1.1 'VT323', monospace"
  button-hero:
    backgroundColor: "{colors.hero-action-bg}"
    textColor: "{colors.hero-action-text}"
    padding: ".85rem 1.5rem"
  button-primary-hover:
    backgroundColor: "{colors.bg}"
    textColor: "{colors.accent}"
  filter:
    backgroundColor: "transparent"
    textColor: "{colors.muted}"
    padding: ".5rem 1rem"
  filter-selected:
    backgroundColor: "{colors.accent}"
    textColor: "{colors.button-text}"
  search:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.text}"
    rounded: "{rounded.input}"
    padding: ".6rem .85rem"
  disclosure:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.muted}"
    padding: "1rem 1.5rem"
---

# Design System: Raevfolio

## Overview

**Creative North Star: "The Pixel Project Library"**

Oversized pixel lettering supplies the identity; the khaki canvas, electric blue, and pink keep the portfolio open and playful. Typography leads the composition, with generous space around the headline and restrained rules separating project choices.

This is a portfolio for employers and clients to explore real work. Its arcade character comes from embedded pixel fonts and color, while readable descriptions, direct links, and native disclosures keep the interaction familiar. The latest user-supplied visual reference supersedes the earlier navy/lime direction.

**Key Characteristics:**
- Oversized Pixelify Sans display with VT323 throughout supporting text.
- Khaki, electric blue, and pink in light mode; violet and pink on charcoal black.
- Flat, square-edged surfaces and thin structural rules.
- Real project descriptions and progressively enhanced navigation.

## Colors

The palette is bright and typographic, with color used to establish hierarchy and action.

### Primary
- **Electric Blue** (light-accent): Hero lettering, primary actions, project links, and selected filters in light mode.
- **Soft Violet** (accent): The corresponding primary role in dark mode.

### Secondary
- **Deep Berry** (light-accent-2) and **Pixel Pink** (accent-2): Secondary links, metadata, and focus outlines in their respective themes.
- **Hot Pink** (hero-action-bg) with **Ink Violet** (hero-action-text): The homepage hero action in both themes; this is a local component exception.

### Neutral
- **Khaki Canvas** (light-bg), **Khaki Surface** (light-surface), and **Muted Rose Surface** (light-surface-2): Light page background, disclosure/input surface, and contact/hover layer.
- **Charcoal Canvas** (bg), **Charcoal Surface** (surface), and **Raised Tone** (surface-2): Dark equivalents, expressed through color rather than shadows.
- Text, muted, and line tokens provide the corresponding foreground, supporting copy, and separator roles. Frontmatter lists exact values for both themes.

The unprefixed color tokens describe the final CSS `:root` values; `body.light` replaces those variables with the light-prefixed values. JavaScript initializes light mode unless a valid theme was saved, and persists explicit choices when storage is available. Without JavaScript the CSS default is dark. Browser chrome metadata follows the active canvas color.

**The Theme Pair Rule.** Apply foreground and surface roles from the same theme; preserve the explicit pink hero-action exception.

## Typography

**Display:** Pixelify Sans, monospace fallback. **Body and labels:** VT323, monospace fallback. Both are embedded in the stylesheet with OFL notices in `FONT-LICENSES.txt`; network font loading is unnecessary.

### Hierarchy
- **Display:** The homepage headline uses the display token, followed by the subtitle token. At 900px and below, headline/subtitle sizes become 10.5vw/5.8vw; at 680px and below they become 10.3vw/6.3vw, with headline line-height 1.
- **Page title:** Compact page introductions use the page-title token.
- **Section headline:** Pixelify Sans 500, clamp(32px,3.1vw,44px)/1.05; contact headlines use clamp(30px,3.5vw,46px)/1.1.
- **Project title:** The project-title token becomes 32px at 680px and below. Practice and skill titles use 29px/1.1, weight 500.
- **Body:** VT323 25px/1.35. Homepage introductory copy is 26px/1.3 and supporting copy is 24px. Disclosure bodies use 24px.
- **Label:** VT323 22px for metadata, counts, notes, and summaries; filters are 23px, reducing to 21px on small screens.
- **Navigation and brand:** Navigation is 27px VT323; the brand is 700 28px/1.2 Pixelify Sans. Small screens use 25px for both.

**The Pixel Voice Rule.** Keep display, navigation, controls, and reading text within the two embedded pixel families.

## Layout

The static site has three pages sharing a sticky header, a centered main container, and footer. Main width is min(1180px, calc(100% - 3rem)); at 680px and below its width is calc(100% - 2rem). The header caps at 1440px, has a minimum height of 88px, and uses viewport-aware horizontal padding.

The homepage hero is centered and block-level, with a large headline, subtitle, introductory copy, and centered actions. Three project choices follow in equal columns with 2rem gaps and a 4rem top margin. On small screens these become vertical rows with a 3rem top margin.

The project library is a vertical list rather than a tile grid. Each entry has metadata, a text column, a 250px link column, and native details beneath. It becomes one column at 680px. About sections use a 1:2 column split and stack at the same breakpoint. Practice areas use three equal columns. Section padding uses the section token; contact panels use clamp(1.5rem,4vw,3rem).

The two layout breakpoints are max-width:900px and max-width:680px. At 900px the footer becomes one column; at 680px header navigation wraps onto a full-width row. Search and filters wrap naturally. Paragraphs default to 70ch, with project descriptions limited to 65ch and disclosure panels to 78ch.

## Elevation & Depth

The interface is flat: there are no authored box shadows or text shadows. Surface and surface-2 create depth through tonal changes. The sticky header uses the page background and z-index 10; the keyboard skip link sits above it at z-index 100.

**Shadow Vocabulary:** None. Use existing surface roles and structural borders.

## Shapes

Forms and content regions are rectangular, with square-edged composition and no pill treatment. Search inputs explicitly set border-radius:0. Project rows and footer use 1px separator rules; desktop project choices begin with a 2px primary-color rule. Primary actions use 2px borders. No decorative raster assets are needed for this identity.

## Components

- **Navigation — plain and readable.** Brand on the left, text navigation and theme control on the right. Active navigation uses the primary color and a 3px underline with .6em offset, identified by `aria-current="page"`. Navigation targets have a 44px minimum height.
- **Primary actions — solid rectangles.** Inline-flex, centered, minimum 50px high, .85rem 1.5rem padding, bold 25px VT323, 2px primary-color border. Hover changes to canvas background with primary text. The hero action uses the explicit hot-pink/ink-violet colors, retaining its pink border on hover.
- **Text links and theme control — lightweight.** Secondary links use the secondary accent. Theme control is underlined text with no border or filled surface, minimum 44px high, and describes the mode it will switch to.
- **Project choices — ruled invitations.** A title, category, and decorative inline arrow form each linked row. Desktop title text is 27px Pixelify Sans (24px at 900px); small screens restore 27px. Hover adds the second surface tone; focus moves the common outline inside the row.
- **Filter buttons — outlined controls.** Minimum 44px high, 1px separator-color border, muted text, transparent background. Selected state uses primary fill, button text, and bold type, with `aria-pressed` carrying state. Hover changes the border to primary.
- **Search — explicit label and square input.** A visible label accompanies a minimum 46px-high, 24px input, with surface fill and separator border. Its desktop maximum width is 420px; mobile removes that maximum. Placeholder uses the muted color at full opacity. Reset is an underlined secondary-color text button.
- **Project entries and details — content first.** Entries use thin top rules and native `details/summary`; the summary has a 44px minimum height and changes to primary on hover. Expanded copy uses the surface fill and 1rem 1.5rem padding. Public links and private-source notes occupy the same supporting column.
- **Contact strip — tonal invitation.** A surface-2 panel with a display heading, supporting copy, and direct contact action; padding scales with the viewport.
- **Result feedback — truthful and quiet.** The live count reflects actual category/text matches. A bordered empty state offers reset guidance; no synthetic project or result is added.

All interactive elements share a 3px secondary-accent `:focus-visible` outline with 5px offset. Linked project rows use -6px offset; targeted project entries receive a separate 2px outline with 10px offset (5px on small screens). There are no authored pressed animations, disabled visuals, or validation-error variants.

Accessibility and progressive enhancement are structural: skip-to-content navigation, semantic landmarks, visible search label, polite live result count, accessible filter state, native disclosures, and descriptive links. Full project content and normal links work without JavaScript; theme and search/filter controls stay hidden until their enhancement initializes. Reduced-motion preference disables smooth scrolling. Hash navigation reveals matching projects after resetting active filters. These are implementation facts, not a claim of a complete accessibility audit.

## Do's and Don'ts

### Do:
- **Do** use Pixelify Sans for major headings and VT323 for supporting text and controls.
- **Do** use the paired light and dark color roles, retaining the hot-pink hero action.
- **Do** preserve the oversized centered homepage headline and three direct project choices.
- **Do** keep the library readable as vertical entries with native details and real search results.
- **Do** retain keyboard focus, visible labels, usable links without JavaScript, and reduced-motion support.
- **Do** distinguish public source links from authorized summaries of private work.

### Don't:
- **Don't** reintroduce the superseded navy/lime identity or replace pixel body typography with a generic sans.
- **Don't** add shadows, pill controls, or decorative rasters to establish the visual identity.
- **Don't** turn the project library into a dense dashboard or hide its core content behind JavaScript.
- **Don't** invent accuracy scores, hosted demos, project results, or links to private repositories.


### Owner-requested white lettering

The light canvas is pale khaki (#e0d6bf), with white primary and supporting lettering in both themes. Headings, links, labels, and navigation use white; blue and pink remain on button fills, rules, focus indicators, and arrows. Light-theme lettering uses a crisp 1px dark keyline (#544733) so the glyphs remain legible against pale surfaces. This is an intentional owner-directed treatment; raw white-to-canvas contrast alone does not meet AA. Dark mode keeps its #181818 canvas and white lettering.

Primary actions and selected filters use #391dc4 in light mode and #4b3494 in dark mode, both with white text. The hero action remains pink, with white keylined text. Hover fills use #302447 with white text. Selection uses blue with white text and no shadow.
