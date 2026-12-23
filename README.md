# Raevfolio

A portfolio of data analytics and applied machine learning projects. Visit the [live site](https://portfolio-site-gold-xi.vercel.app) for the home, projects, and about pages.

The project library contains 12 distinct projects drawn from the owner's six repositories. Search and category filters enhance server-independent HTML; all entries and native project details remain available without JavaScript. Private projects have authorized summaries and public application links where available, without publishing private source links.

## Design and content

- Pixelify Sans display type and VT323 body type are embedded in `styles.css`, so pixel typography does not depend on a third-party font request. `FONT-LICENSES.txt` retains their SIL Open Font Licenses.
- Light mode uses a pale khaki canvas with white pixel lettering, electric blue, and pink inspired by the supplied visual reference. A persistent charcoal-black dark theme is available; storage-denied environments still work. Without JavaScript, the CSS dark theme and all static content remain available.
- Edit project descriptions, tools, details, links, and categories in `projects.html`. Keep the homepage project selection and total consistent when adding or removing entries.
- `PRODUCT.md` records scope and content constraints; `DESIGN.md` records the implemented visual system.
- The portfolio describes notebooks and API prototypes accurately and does not imply that model endpoints run on the static deployment.

## Repository map

- Static website: `index.html`, `projects.html`, `about.html`, `styles.css`, and `script.js`.
- Optional Flask API: `app.py` contains model-backed demo endpoints.
- Stock viewer: `stock_viewer.py` is a separate Streamlit entry point.
- Hosting options: [DEPLOYMENT.md](DEPLOYMENT.md).

## Run locally

Serve the static pages with `python -m http.server 8000`, then open `http://localhost:8000`.

To run the Flask API, install `requirements.txt` and run `python app.py`. Model-backed endpoints use the serialized files in `models/`, which are tracked in this repository. Check the model paths in `app.py` for the demo you want to run.

## Deployment status

The current Vercel configuration serves the static pages. Flask and model files are not included in that static deployment, so prediction features require a separate backend and a matching `API_BASE` in `config.js`. See [DEPLOYMENT.md](DEPLOYMENT.md) for setup notes.

