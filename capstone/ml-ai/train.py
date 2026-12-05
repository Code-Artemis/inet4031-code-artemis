import csv
import json
import joblib
import numpy as np
from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.dummy import DummyClassifier
from sklearn.metrics import accuracy_score, f1_score

np.random.seed(42)

folder = Path(__file__).parent

# Load the dataset
with open(folder / "dataset.csv") as file:
    rows = list(csv.DictReader(file))

titles = [row["title"] for row in rows]
categories = [row["category"] for row in rows]
severities = [row["severity"] for row in rows]

# Split the dataset into training and testing data
X_train, X_test, cat_train, cat_test, sev_train, sev_test = (
    train_test_split(
        titles,
        categories,
        severities,
        test_size=0.20,
        random_state=42
    )
)

metrics = {}

# Train and evaluate a model
def train_model(name, y_train, y_test):

    # Create the baseline
    baseline = DummyClassifier(strategy="most_frequent")
    baseline.fit(X_train, y_train)
    baseline_predictions = baseline.predict(X_test)

    # Create and train the machine learning model
    model = Pipeline([
        ("tfidf", TfidfVectorizer()),
        ("classifier", LogisticRegression(
            max_iter=1000,
            random_state=42
        ))
    ])

    model.fit(X_train, y_train)
    predictions = model.predict(X_test)

    # Calculate performance metrics
    metrics[name] = {
        "baseline_accuracy": accuracy_score(
            y_test, baseline_predictions
        ),
        "baseline_macro_f1": f1_score(
            y_test, baseline_predictions,
            average="macro", zero_division=0
        ),
        "model_accuracy": accuracy_score(
            y_test, predictions
        ),
        "model_macro_f1": f1_score(
            y_test, predictions,
            average="macro", zero_division=0
        )
    }

    # Save the trained model
    joblib.dump(model, folder / f"{name}_model.joblib")

# Train both models
train_model("category", cat_train, cat_test)
train_model("severity", sev_train, sev_test)

# Record dataset information
metrics["dataset"] = {
    "total_tickets": len(rows),
    "training_tickets": len(X_train),
    "testing_tickets": len(X_test),
    "random_seed": 42
}

# Save the metrics
with open(folder / "metrics.json", "w") as file:
    json.dump(metrics, file, indent=4)

print(json.dumps(metrics, indent=4))
print("Training completed successfully.")
