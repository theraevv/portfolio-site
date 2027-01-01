# Portfolio Site Audit

Audit date: 2026-12-17. Scope: repository metadata, deployment configuration, Flask API source, dependency manifests, and project/model layout. Static review only; model artifacts and production deployment were not executed.

## High priority

### 1. Flask static route could expose non-frontend repository files

File: `app.py`

The application originally configured the repository root as Flask's static directory. That can make arbitrary repository files addressable through the static route, including Python source and serialized model artifacts, rather than only frontend assets.

Proposed fix in the portfolio hardening PR:
- Disable Flask's default static route.
- Serve only a narrow allowlist of frontend file extensions.
- Resolve files from the repository path rather than the process working directory.
- Return a generic 404 for hidden files and non-frontend artifacts.

### 2. Prediction endpoints do not implement authentication or rate limiting

File: `app.py`

Prediction endpoints are public. Add request throttling and abuse controls before exposing the API broadly. If any endpoint is intended to return private or user-specific information, implement server-side authentication and authorization.

### 3. Input validation needs domain bounds

The API checks for missing and non-numeric fields in several routes, but it does not consistently enforce finite values or valid domain ranges. Add explicit validation for NaN/infinity, age, soil measurements, and questionnaire scales based on the training data schema. Do not invent ranges; derive them from the training dataset and model documentation.

### 4. Model compatibility and provenance are undocumented

The repository includes serialized joblib/pickle artifacts. Record the training Python version, scikit-learn/joblib versions, dataset source/license, preprocessing pipeline, feature order, evaluation split, and metrics for every artifact. Only load trusted serialized artifacts.

## Medium priority

### 5. Dependency manifests are not pinned

The current requirements files use unpinned package names. This makes deployments non-reproducible and can break serialized scikit-learn models after dependency upgrades. Pin a tested environment after confirming compatibility with each artifact.

### 6. Deployment documentation was inconsistent

The previous guide described a Vercel serverless Flask setup while the repository's current Vercel configuration deploys static assets and excludes the Python API and models. The portfolio hardening PR documents the actual three deployment targets: static frontend, separate Flask API, and separate Streamlit stock viewer.

### 7. No automated API test suite

Add tests for:
- Missing and malformed request fields.
- Non-finite numeric values.
- Model artifact loading failures.
- Each endpoint's expected response schema.
- Static route allowlisting (for example, frontend CSS is served but `/models/*.pkl` and `/app.py` are not).

## Additional recommendations

- Add a health/readiness endpoint distinct from the HTML homepage.
- Return generic client-facing errors and keep stack traces in server logs only.
- Keep health-related demos clearly labeled as educational and non-diagnostic.
- Avoid presenting model confidence as calibrated probability unless calibration has been measured.
- Keep the Streamlit app and Flask API dependency sets separate.
