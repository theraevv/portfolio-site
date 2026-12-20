# Raevfolio

A portfolio of data analytics and applied machine learning projects. Visit the [live site](https://portfolio-site-gold-xi.vercel.app) for the home, projects, and about pages.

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
