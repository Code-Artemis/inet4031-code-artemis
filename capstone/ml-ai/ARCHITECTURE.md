# Machine Learning and AI Architecture

## Project Overview

The purpose of this project is to create a machine learning
service that suggests categories and severity levels for
IT support tickets. This will help support desk employees
prioritize tickets more efficiently.

## Dataset

The dataset will contain 5,000 fake support tickets.
Each ticket will contain a title, category, and severity level.
A fixed random seed of 42 will be used to make the dataset duplicable.

The dataset will be stored in a separate CSV file instead
of modifying the existing PostgreSQL database. This reduces any difficulties and avoids disrupting the existing application.

## Categories

- Printers: Printing and shipping label issues.
- Access: Login, password, and account issues.
- Network: Internet, Wi-Fi, and connectivity issues.
- Scanners: Handheld scanner and scanning issues.
- Applications: Software and application issues.

## Severity Levels

- Low: Minor issues that do not prevent employees from working.
- Medium: Issues that disrupt some employees or operations.
- High: Major outages that prevent critical business operations.

## Labeling Rules

Categories will be assigned based on the type of equipment
or service affected. Severity will be assigned based on
the scope and impact of the issue.

Ticket titles will use different wording and descriptions
to reduce repetitive patterns in the training data.

## Machine Learning Approach

Two Logistic Regression models will be trained using TF-IDF.
One model will predict the category, and the other will
predict the severity.

The dataset will be divided so that 80% is used for training
and 20% for testing. The model’s performance will be compared
to a baseline model that always predicts the most common label.

## Compliance and Limitations

All training data will be fake. No real customer or
employee information will be used.

Predictions are advisory only. Employees will make the
final decisions. The models may produce incorrect
predictions and may not generalize to real support tickets.

## Data Quality and Reproducibility

The dataset contains 5,000 fake support tickets
across five categories and three severity levels.

Different issue descriptions, impact descriptions,
and depot numbers are used to create variation.

A 3% chance of changing the severity label is included
to introduce label noise and make the dataset less
predictable.

The dataset still uses predefined sentence patterns.
Therefore, high model accuracy does not necessarily
mean the model will perform equally well on real tickets.
A separate test with unfamiliar wording will help
evaluate this limitation.

Reproducibility was verified by generating the dataset
twice using random seed 42. Both files produced identical
SHA-256 hashes.

## Inference Service

The machine learning service will use Flask to receive
support ticket titles and return category and severity
predictions.

Both trained models will be loaded when the service
starts instead of loading them for every request.

## API Contract

Prediction endpoint: POST /predict

Example request:

{
    "title": "Network connection is down at every warehouse"
}

Example response:

{
    "category": "Network",
    "severity": "High",
    "confidence": 0.95,
    "advisory": true
}

The confidence value will be the lower of the two
models' highest predicted probabilities.

Missing, empty, or invalid ticket titles will return
HTTP 400 with an error message.

The GET /health endpoint will verify that the service
is running.

## Deployment

The inference service will run in a Docker container
inside the existing k3s cluster.

The service will listen on port 5001. Port 9290 will
be used for local port-forward testing.

The Deployment, Service, and NetworkPolicy will be
managed through OpenTofu in week-5/ml-infer.tf.

The container will run as a non-root user with CPU
and memory requests and limits.

## Network Security

The NetworkPolicy will allow incoming traffic from
the existing web pods labeled app=web on port 5001.

Unauthorized pods will be blocked from accessing
the inference service.

## Performance Requirements

- Prediction response time must be under 500 ms.
- Combined added pod memory limits must be under 512Mi.
- Docker image size must be under 600 MB.

## Application Integration

The inference service will remain separate from the
existing web application and PostgreSQL database.

Predictions will be tested using curl. Suggestions
are advisory only and will not automatically modify
support tickets.
