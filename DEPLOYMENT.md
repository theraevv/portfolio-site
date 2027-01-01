# Deployment guide

This repository contains three different runtime targets. They should be deployed independently.

## 1. Static portfolio frontend (Vercel)

The Vercel configuration serves the HTML, CSS, and JavaScript assets. It does not deploy the Flask API or the serialized ML models; those are excluded by `.vercelignore`.

1. Import this repository into Vercel.
2. Use the **Other** framework preset.
3. Leave the build command empty.
4. Set the output directory to the repository root (or follow the Vercel static deployment defaults for this configuration).
5. Deploy the site.

The frontend's `config.js` currently uses same-origin API requests outside local development. Because the Flask API is a separate service, set the production API base URL in `config.js` to the deployed backend origin before deploying the frontend.

## 2. Flask ML API (Render or another Python host)

Deploy the Flask application as a separate Python web service.

- Root directory: repository root
- Build command: `pip install -r requirements-api.txt`
- Start command: `gunicorn app:app`
- Required model files: preserve the `models/` directory and its expected filenames in the deployed service.

Configure the `CORS_ORIGINS` environment variable on the API host with the exact production frontend origin(s), comma-separated. For example:

```text
CORS_ORIGINS=https://your-portfolio.vercel.app
```

Do not include a trailing slash in an origin. For local development, the application defaults to common localhost origins.

After deployment, test the API health and each prediction endpoint. Confirm the deployed model artifacts are compatible with the installed scikit-learn/joblib versions.

## 3. Stock Viewer (Streamlit Community Cloud)

Deploy `stock_viewer.py` as a separate Streamlit app.

- Main file: `stock_viewer.py`
- Dependencies: `requirements-stock.txt`

If the deployment interface requires a file named `requirements.txt`, configure the app with the appropriate dependency file or use a dedicated deployment branch. Do not install the full ML API stack unnecessarily.

## Important deployment limitations

- The Flask API currently uses a configurable CORS allowlist, but CORS is not authentication.
- The health-related predictions are demonstrations and must not be used for diagnosis or treatment.
- Model files are serialized Python artifacts. Only deploy trusted artifacts and keep the training/runtime library versions compatible.
- Dependency files currently specify package names without exact pins. Establish and test a lock/pinned environment before treating deployment as reproducible.
- Do not claim that the Vercel static deployment also hosts the Flask prediction API.
