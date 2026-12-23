# Raev Epong portfolio

A static portfolio of data analytics, applied machine learning, and web applications. The showcase and searchable project index both contain twelve distinct projects, ordered from more complete applications through smaller experiments. This is editorial ordering, not a benchmark score.

## Site map

- `index.html`: portrait-led Home page matching the supplied visual reference, followed by every project in the established order.
- `projects.html`: the complete ordered collection with progressive search and category filtering.
- `about.html`: background, tools, work links, and direct contact.
- `styles.css`: the responsive orange/burgundy portrait design, dark-default and optional light themes, and embedded Public Sans.
- `script.js`: screenshot-preview switching, project filters, theme persistence, and the preserved JSON fetch helper.
- `assets/`: browser captures from the public deployed applications; `provenance.json` records sources and interface states. Screenshot results belong to their captured run, not a forecast guarantee.
- `FONT-LICENSES.txt`: the fonts' SIL Open Font License notices.
- `PRODUCT.md` and `DESIGN.md`: product truth and the current visual system.

Public repositories have source links. Authorized summaries of private projects omit private code and repository links. Project descriptions distinguish deployed interfaces, local applications, notebooks, and educational prototypes. No fabricated model scores or business outcomes are used.

## Run locally

Serve this directory with `python -m http.server 8000`, then open `http://localhost:8000`. The three static pages also open directly from disk. All project content, links, and native details remain usable without JavaScript. Search, screenshot controls, and the theme switch appear only after their enhancements initialize. Theme switching works when browser storage is unavailable.

Project content is static in the two work pages. When adding a project, update both pages and preserve their shared order; keep category values consistent with the index filter controls. Add image sources and capture states to `assets/provenance.json` when adding a real interface screenshot.

## Deployment

`vercel.json` serves HTML, CSS, JavaScript, and `assets/**` as static files. Fonts are embedded so there is no runtime font-provider dependency. The optional Flask API (`app.py` and `models/`) and separate Streamlit stock viewer are not served by this static deployment. Existing backend configuration remains unchanged; see `DEPLOYMENT.md`.

Model-backed demos require their own host, dependencies, model artifacts, and configuration. The portfolio does not call those endpoints or imply they are running as part of this static site.

## Validation

All three routes were checked in Chromium at 320, 390, 768, 1024, and 1440 pixels for overflow. The checks exercise loaded fonts and images, the shared twelve-project order, screenshot switching, theme persistence, combined search/category filters, empty/reset states, anchor recovery, native details, keyboard skip navigation, reduced motion, disabled JavaScript, and denied storage. Real deployed applications were opened for interface captures; this is not a comprehensive application or model-accuracy audit.

The latest reference uses a warm orange-to-burgundy hero, the owner-supplied portrait, large white type, rounded dark sections, and pill contact actions. The portrait background was extracted with the built-in imagegen tool; assets/raev-portrait.png.json records provenance. Header text and focus rings stay white over the hero in both themes. Theme preferences use the raev-portfolio-theme storage key. The tool strip names technologies used in the repositories, rather than claiming client endorsements.

