# Raev Portfolio

Personal portfolio showcasing machine-learning demos and small data applications.

## Projects

The site currently presents these demonstrations:

- **Crop Recommendation** — predicts suitable crops from soil and weather inputs.
- **Early Diabetes Awareness** — an educational classification demo; not a diagnostic tool.
- **Mental Health Awareness** — experimental screening-style predictions; not a clinical assessment.
- **Spam Detection** — classifies message text as likely spam or ham.
- **News Sentiment Analysis** — classifies text as negative, neutral, or positive.
- **Stock Viewer** — a separate Streamlit application for exploring historical market data.

## Tech stack

- Frontend: HTML, CSS, JavaScript
- API: Python, Flask, Flask-CORS
- ML/data: scikit-learn, joblib, NumPy, pandas
- Additional app: Streamlit and yfinance
- Hosting: Vercel frontend configuration; Python API requires a compatible Python host

## Run locally

1. Create and activate a virtual environment.
2. Install dependencies:

   ```bash
   python -m pip install -r requirements.txt
   ```

3. Start the Flask API:

   ```bash
   python app.py
   ```

4. Open `http://127.0.0.1:5000`.

The frontend configuration points local browser requests to `http://localhost:5000`. For production, configure the frontend API base URL to the deployed API origin and restrict CORS to the actual frontend domain.

## API routes

| Method | Route | Purpose |
|---|---|---|
| POST | `/api/predict` | Crop recommendation |
| POST | `/api/predict/diabetes` | Diabetes awareness demo |
| POST | `/api/predict/mental` | Experimental mental-health indicator demo |
| POST | `/api/predict/sentiment` | News/text sentiment |
| POST | `/api/predict/spam` | Spam detection |

Send JSON request bodies matching the feature names expected by each endpoint. See `app.py` for the current input schema.

## Model artifacts

The application loads serialized model artifacts from `models/` at startup. These artifacts are currently stored in this repository. Only load model files from trusted sources: joblib/pickle-based artifacts can execute code when deserialized.

If you change or retrain a model, document its dataset, preprocessing, feature order, evaluation method, metrics, and training environment. Keep model and preprocessing versions compatible.

## Important limitations

- Predictions are demonstrations, not professional agricultural, financial, or medical advice.
- The health-related demos must not be used for diagnosis, treatment, or clinical decisions.
- Model confidence is not the same as calibrated real-world probability.
- The Stock Viewer depends on the external yfinance service and is not the same process as the Flask API.

## Repository layout

- `index.html`, `projects.html`, `about.html`: site pages
- `styles.css`, `script.js`, `config.js`: frontend assets and API configuration
- `app.py`: Flask API and model inference
- `models/`: serialized model artifacts and sentiment preprocessing
- `stock_viewer.py`: Streamlit stock dashboard

## Next engineering improvements

- Add automated tests for API validation and model inference.
- Pin and separate production dependencies from Streamlit-only dependencies.
- Restrict CORS to the deployed frontend origin.
- Add a health/readiness endpoint and structured logging.
- Record model provenance and reproducible training instructions.
