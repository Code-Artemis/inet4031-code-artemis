# Machine Learning and AI Architecture

## Project Overview

The purpose of this project is to create a machine learning
service that suggests categories and severity levels for
IT support tickets. This will help support desk employees
prioritize tickets more efficiently.

## Dataset

The dataset will contain 5,000 synthetic support tickets.
Each ticket will contain a title, category, and severity.
A fixed random seed of 42 will be used to make the dataset
reproducible.

The dataset will be stored in a separate CSV file instead
of modifying the existing PostgreSQL database. This reduces
complexity and avoids disrupting the existing application.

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

The dataset will be divided into 80% training data and
20% testing data. Model performance will be compared
against a most-frequent-label baseline.

## Compliance and Limitations

All training data will be fake. No real customer or
employee information will be used.

Predictions are advisory only. Employees will make the
final decisions. The models may produce incorrect
predictions and may not generalize to real support tickets.

## Data Quality and Reproducibility

The dataset contains 5,000 synthetic support tickets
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
