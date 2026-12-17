import importlib.util
import os
import re

import joblib
import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import HashingVectorizer
from flask import Flask, jsonify, request, send_from_directory
from flask_cors import CORS

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
app = Flask(__name__, static_folder=None)
allowed_origins = [
    origin.strip()
    for origin in os.getenv(
        "CORS_ORIGINS",
        "http://localhost:5500,http://127.0.0.1:5500,http://localhost:3000,http://127.0.0.1:3000"
    ).split(",")
    if origin.strip()
]
CORS(app, origins=allowed_origins)

MODELS_DIR = os.path.join(os.path.dirname(__file__), "models")
CROP_MODEL_PATH = os.path.join(MODELS_DIR, "crop_model.pkl")
DIABETES_MODEL_PATH = os.path.join(MODELS_DIR, "diabetes_model.pkl")
MENTAL_BURN_MODEL_PATH = os.path.join(MODELS_DIR, "mental_burn_model.pkl")
MENTAL_DEP_MODEL_PATH = os.path.join(MODELS_DIR, "mental_dep_model.pkl")
MENTAL_ANX_MODEL_PATH = os.path.join(MODELS_DIR, "mental_anx_model.pkl")
SPAM_MODEL_PATH = os.path.join(MODELS_DIR, "spam_model.pkl")
NEWS_SENTIMENT_DIR = os.path.join(MODELS_DIR, "news-segmentation")
NEWS_MODEL_PATH = os.path.join(NEWS_SENTIMENT_DIR, "sentiment_model.pkl")
NEWS_VECTORIZER_PATH = os.path.join(NEWS_SENTIMENT_DIR, "tfidf_vectorizer.pkl")
NEWS_PREPROCESS_PATH = os.path.join(NEWS_SENTIMENT_DIR, "nlp_preprocess.py")
NEWS_LABEL_MAP = {
    0: "Negative",
    1: "Neutral",
    2: "Positive",
}

CROP_FEATURE_ORDER = ["N", "P", "K", "temperature", "humidity", "ph", "rainfall"]
DIABETES_FEATURE_ORDER = [
    "Age",
    "Gender",
    "Polyuria",
    "Polydipsia",
    "sudden weight loss",
    "weakness",
    "Polyphagia",
    "Genital thrush",
    "visual blurring",
    "Itching",
    "Irritability",
    "delayed healing",
    "partial paresis",
    "muscle stiffness",
    "Alopecia",
    "Obesity"
]
MENTAL_FEATURE_ORDER = [
    "Age",
    "Gender",
    "Occupation",
    "Daily_Screen_Time",
    "Social_Media_Usage",
    "Night_Usage",
    "Sleep_Hours",
    "Stress_Level",
    "Work_Study_Hours",
    "Physical_Activity",
    "Social_Interaction_Score",
    "Caffeine_Intake",
    "Smoking",
    "Alcohol"
]
SPAM_THRESHOLD = 0.4
SPAM_KEYWORD_BOOST = 0.2
SPAM_HINT_KEYWORDS = {
    "win",
    "winner",
    "prize",
    "free",
    "offer",
    "limited",
    "discount",
    "cash",
    "urgent",
    "verify",
    "click",
    "buy now",
    "claim",
    "iphone",
    "suspended"
}

GENDER_MAP = {"Female": 0, "Male": 1}
YES_NO_MAP = {"No": 0, "Yes": 1}
PHYSICAL_ACTIVITY_MAP = {"Low": 0, "Medium": 1, "Moderate": 1, "High": 2}


def load_model(path):
    if not os.path.exists(path):
        return None, f"Model file not found: {path}"
    try:
        return joblib.load(path), None
    except Exception as exc:
        return None, f"Failed to load model: {exc}"


def load_module_from_path(name, path):
    if not os.path.exists(path):
        return None, f"Module file not found: {path}"
    try:
        spec = importlib.util.spec_from_file_location(name, path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        return module, None
    except Exception as exc:
        return None, f"Failed to load module: {exc}. Install missing Python dependencies with `pip install -r requirements.txt`." 


def fallback_pre_process(text):
    if not isinstance(text, str):
        return ""
    text = text.lower()
    text = re.sub(r'http\S+|www\S+|https\S+', '', text)
    text = re.sub(r'@\w+', '', text)
    text = re.sub(r'\d+', '', text)
    text = re.sub(r'[^\w\s]', ' ', text)
    text = re.sub(r'\s+', ' ', text).strip()

    stopwords = {
        'the','and','for','with','that','this','have','from','are','was','were','but','not','you','your',
        'our','they','them','his','her','she','he','its','it','on','in','at','by','an','a','of','to','as',
        'is','be','been','being','do','does','did','so','if','or','just','about','out','up','into','more',
        'all','we','what','when','where','who','why','how','which','would','could','should','there','here',
        'their','than','then','also','may','can','will','over','after','before','because','while','while'
    }

    tokens = [tok for tok in text.split() if len(tok) > 2 and tok not in stopwords]
    normalized = []
    for tok in tokens:
        if tok.endswith('ies'):
            tok = tok[:-3] + 'y'
        elif tok.endswith('ing'):
            tok = tok[:-3]
        elif tok.endswith('ed'):
            tok = tok[:-2]
        elif tok.endswith('es') and len(tok) > 4:
            tok = tok[:-2]
        elif tok.endswith('s') and len(tok) > 3:
            tok = tok[:-1]
        normalized.append(tok)

    return ' '.join(normalized).strip()


crop_model, crop_model_error = load_model(CROP_MODEL_PATH)
diabetes_model, diabetes_model_error = load_model(DIABETES_MODEL_PATH)
mental_burn_model, mental_burn_model_error = load_model(MENTAL_BURN_MODEL_PATH)
mental_dep_model, mental_dep_model_error = load_model(MENTAL_DEP_MODEL_PATH)
mental_anx_model, mental_anx_model_error = load_model(MENTAL_ANX_MODEL_PATH)
spam_model, spam_model_error = load_model(SPAM_MODEL_PATH)
news_sentiment_model, news_sentiment_model_error = load_model(NEWS_MODEL_PATH)
news_tfidf_vectorizer, news_tfidf_vectorizer_error = load_model(NEWS_VECTORIZER_PATH)
news_preprocess_module, news_preprocess_error = load_module_from_path(
    "news_sentiment_preprocess", NEWS_PREPROCESS_PATH
)

expected_features = getattr(spam_model, "n_features_in_", None)
spam_vectorizer = None
if spam_model is not None and expected_features:
    spam_vectorizer = HashingVectorizer(
        n_features=int(expected_features),
        ngram_range=(1, 2),
        alternate_sign=False
    )


def predict_numeric(model, values):
    row = np.array(values, dtype=float).reshape(1, -1)
    try:
        return model.predict(row)[0]
    except Exception:
        frame = pd.DataFrame([values])
        return model.predict(frame)[0]


def spam_keyword_hits(text):
    lower = text.lower()
    score = 0
    for keyword in SPAM_HINT_KEYWORDS:
        if keyword in lower:
            score += 1
    return score


def build_mental_frame(payload, model):
    expected_columns = list(getattr(model, "feature_names_in_", []))
    if not expected_columns:
        return pd.DataFrame([payload])

    row = {}
    for column in expected_columns:
        if column.startswith("Occupation_"):
            row[column] = 0.0
        else:
            row[column] = payload.get(column)

    if "Gender" in row:
        row["Gender"] = float(GENDER_MAP.get(str(payload.get("Gender", "")).strip(), 0))

    if "Physical_Activity" in row:
        activity_value = str(payload.get("Physical_Activity", "")).strip()
        row["Physical_Activity"] = float(PHYSICAL_ACTIVITY_MAP.get(activity_value, 0))

    occupation_value = str(payload.get("Occupation", "")).strip()
    occupation_column = f"Occupation_{occupation_value}"
    if occupation_value and occupation_column in row:
        row[occupation_column] = 1.0

    return pd.DataFrame([row], columns=expected_columns)


@app.route("/")
def index():
    return send_from_directory(BASE_DIR, "index.html")


@app.get("/<path:filename>")
def serve_frontend_asset(filename):
    # Only expose frontend assets. Do not let Flask's static route publish
    # Python source, model artifacts, environment files, or repository metadata.
    allowed_extensions = {
        ".html", ".css", ".js", ".svg", ".png", ".jpg", ".jpeg",
        ".webp", ".gif", ".ico", ".woff", ".woff2", ".ttf"
    }
    parts = filename.replace("\\", "/").split("/")
    extension = os.path.splitext(filename)[1].lower()
    if any(part.startswith(".") for part in parts) or extension not in allowed_extensions:
        return jsonify({"error": "Not found."}), 404
    return send_from_directory(BASE_DIR, filename)


@app.post("/api/predict")
def predict_crop():
    if crop_model is None:
        return jsonify({"error": crop_model_error}), 500

    payload = request.get_json(silent=True) or {}

    try:
        values = [float(payload[key]) for key in CROP_FEATURE_ORDER]
    except KeyError as exc:
        return jsonify({"error": f"Missing input field: {exc.args[0]}"}), 400
    except (TypeError, ValueError):
        return jsonify({"error": "All fields must be numeric."}), 400

    try:
        input_frame = pd.DataFrame([values], columns=CROP_FEATURE_ORDER)
        prediction = crop_model.predict(input_frame)[0]
        probabilities = crop_model.predict_proba(input_frame)[0]
        classes = crop_model.classes_
        top3_indices = probabilities.argsort()[-3:][::-1]
        top3 = [
            {
                "crop": str(classes[i]),
                "confidence": round(float(probabilities[i]) * 100, 1)
            }
            for i in top3_indices
        ]
    except Exception as exc:
        app.logger.exception("Model prediction failed")
        return jsonify({"error": "Model prediction failed."}), 500

    return jsonify({"label": str(prediction), "results": top3})


@app.post("/api/predict/diabetes")
def predict_diabetes():
    if diabetes_model is None:
        return jsonify({"error": diabetes_model_error}), 500

    payload = request.get_json(silent=True) or {}
    missing_fields = [name for name in DIABETES_FEATURE_ORDER if name not in payload]
    if missing_fields:
        return jsonify({"error": f"Missing input field: {missing_fields[0]}"}), 400

    row = {name: payload.get(name) for name in DIABETES_FEATURE_ORDER}
    try:
        row["Age"] = float(row["Age"])
    except (TypeError, ValueError):
        return jsonify({"error": "Age must be numeric."}), 400

    for feature in DIABETES_FEATURE_ORDER:
        if feature in {"Age", "Gender"}:
            continue
        value = str(row[feature]).strip()
        if value not in YES_NO_MAP:
            return jsonify({"error": f"{feature} must be Yes or No."}), 400
        row[feature] = YES_NO_MAP[value]

    gender_value = str(row["Gender"]).strip() if "Gender" in row else ""
    if gender_value not in GENDER_MAP:
        return jsonify({"error": "Gender must be Male or Female."}), 400
    row["Gender"] = GENDER_MAP[gender_value]

    try:
        frame = pd.DataFrame([row], columns=DIABETES_FEATURE_ORDER)
        prediction = diabetes_model.predict(frame)[0]
    except Exception as exc:
        app.logger.exception("Model prediction failed")
        return jsonify({"error": "Model prediction failed."}), 500

    if str(prediction) in {"1", "Positive", "positive", "True", "true"}:
        label = "Positive"
    else:
        label = "Negative"
    return jsonify({"label": label})


@app.post("/api/predict/mental")
def predict_mental():
    model_errors = [
        mental_burn_model_error,
        mental_dep_model_error,
        mental_anx_model_error
    ]
    if any(err for err in model_errors):
        return jsonify({"error": next(err for err in model_errors if err)}), 500

    payload = request.get_json(silent=True) or {}
    missing_fields = [name for name in MENTAL_FEATURE_ORDER if name not in payload]
    if missing_fields:
        return jsonify({"error": f"Missing input field: {missing_fields[0]}"}), 400

    row = {name: payload.get(name) for name in MENTAL_FEATURE_ORDER}
    numeric_fields = [
        "Age",
        "Daily_Screen_Time",
        "Social_Media_Usage",
        "Night_Usage",
        "Sleep_Hours",
        "Stress_Level",
        "Work_Study_Hours",
        "Social_Interaction_Score",
        "Caffeine_Intake",
        "Smoking",
        "Alcohol"
    ]
    try:
        for field in numeric_fields:
            row[field] = float(row[field])
    except (TypeError, ValueError):
        return jsonify({"error": "One or more numeric mental health fields are invalid."}), 400

    try:
        frame = build_mental_frame(row, mental_burn_model)
        burnout = mental_burn_model.predict(frame)[0]
        depression = mental_dep_model.predict(frame)[0]
        anxiety = mental_anx_model.predict(frame)[0]
    except Exception as exc:
        app.logger.exception("Model prediction failed")
        return jsonify({"error": "Model prediction failed."}), 500

    return jsonify(
        {
            "burnout": str(burnout),
            "depression": str(depression),
            "anxiety": str(anxiety)
        }
    )


@app.post("/api/predict/sentiment")
def predict_sentiment():
    if news_sentiment_model is None:
        return jsonify({"error": news_sentiment_model_error}), 500
    if news_tfidf_vectorizer is None:
        return jsonify({"error": news_tfidf_vectorizer_error}), 500

    payload = request.get_json(silent=True) or {}
    text = str(payload.get("text", "")).strip()
    if not text:
        return jsonify({"error": "Text is required."}), 400

    try:
        preprocess_fn = getattr(news_preprocess_module, "pre_process", None) if news_preprocess_module is not None else None
        if preprocess_fn is None:
            preprocess_fn = fallback_pre_process

        cleaned = preprocess_fn(text)
        if not isinstance(cleaned, str):
            cleaned = ""
        vector = news_tfidf_vectorizer.transform([cleaned])
        prediction = news_sentiment_model.predict(vector)[0]

        if isinstance(prediction, int):
            label = NEWS_LABEL_MAP.get(prediction, str(prediction).title())
        else:
            prediction_text = str(prediction).strip()
            if prediction_text.isdigit():
                label = NEWS_LABEL_MAP.get(int(prediction_text), prediction_text.title())
            else:
                label = prediction_text.title()

        confidence = None
        if hasattr(news_sentiment_model, "predict_proba"):
            probabilities = news_sentiment_model.predict_proba(vector)[0]
            confidence = round(float(max(probabilities)) * 100, 1)

        response = {"label": label}
        if confidence is not None:
            response["confidence"] = confidence
        if news_preprocess_module is None:
            response["warning"] = "Using fallback preprocessing because sentiment preprocess module could not be loaded."
        return jsonify(response)
    except Exception as exc:
        app.logger.exception("Model prediction failed")
        return jsonify({"error": "Model prediction failed."}), 500


@app.post("/api/predict/spam")
def predict_spam():
    if spam_model is None:
        return jsonify({"error": spam_model_error}), 500

    payload = request.get_json(silent=True) or {}
    message = (payload.get("message") or "").strip()
    if not message:
        return jsonify({"error": "Message is required."}), 400

    try:
        if spam_vectorizer is not None:
            model_input = spam_vectorizer.transform([message])
        else:
            model_input = [message]

        spam_score = None
        if hasattr(spam_model, "predict_proba"):
            probs = spam_model.predict_proba(model_input)[0]
            model_spam_score = float(probs[1]) if len(probs) > 1 else float(probs[0])
            keyword_count = spam_keyword_hits(message)
            boosted_score = min(1.0, model_spam_score + keyword_count * SPAM_KEYWORD_BOOST)
            spam_score = boosted_score
            prediction = "spam" if boosted_score >= SPAM_THRESHOLD else "ham"
        else:
            prediction = spam_model.predict(model_input)[0]
    except Exception as exc:
        app.logger.exception("Model prediction failed")
        return jsonify({"error": "Model prediction failed."}), 500

    result = {"label": str(prediction)}
    if spam_score is not None:
        result["spam_score"] = round(spam_score, 4)
        result["threshold"] = SPAM_THRESHOLD
        result["keyword_hits"] = spam_keyword_hits(message)
    return jsonify(result)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
