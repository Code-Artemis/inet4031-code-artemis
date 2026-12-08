from flask import Flask, request, jsonify
from pathlib import Path
import joblib

app = Flask(__name__)

# Locate the trained models
folder = Path(__file__).resolve().parent.parent

# Load both models when the service starts
category_model = joblib.load(folder / "category_model.joblib")
severity_model = joblib.load(folder / "severity_model.joblib")


# Health check outcome
@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok"})


# Prediction outcome
@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json(silent=True)

    # Validate the request
    if not isinstance(data, dict):
        return jsonify({"error": "Invalid request"}), 400

    title = data.get("title")

    if not isinstance(title, str) or not title.strip():
        return jsonify({"error": "A valid title is required"}), 400

    # Predict category and severity
    category = category_model.predict([title])[0]
    severity = severity_model.predict([title])[0]

    # Calculate confidence
    category_confidence = category_model.predict_proba([title])[0].max()
    severity_confidence = severity_model.predict_proba([title])[0].max()

    confidence = min(category_confidence, severity_confidence)

    # Return the prediction
    return jsonify({
        "category": str(category),
        "severity": str(severity),
        "confidence": round(float(confidence), 4),
        "advisory": True
    })


# Start the Flask service
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)
