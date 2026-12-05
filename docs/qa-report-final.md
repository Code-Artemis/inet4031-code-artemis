# Final Sprint QA Report

## Project: Machine Learning and AI

## Purpose

The purpose of this report is to verify that the machine
learning service meets the project requirements and works
as intended.

## Test Cases

| ID | Test | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| QA-01 | Dataset size | At least 5,000 tickets | 5,000 tickets | Pass |
| QA-02 | Category coverage | At least 4 categories | 5 categories | Pass |
| QA-03 | Severity coverage | At least 3 severity levels | 3 severity levels | Pass |
| QA-04 | Dataset reproducibility | Identical SHA-256 hashes | Hashes matched | Pass |
| QA-05 | Train/test split | Separate training and testing data | 4,000 training and 1,000 testing tickets | Pass |
| QA-06 | Severity accuracy | At least 80% | 97% | Pass |
| QA-07 | Category macro F1 | Score is reported | 1.0000 | Pass |
| QA-08 | Severity macro F1 | Score is reported | 0.9701 | Pass |
| QA-09 | Baseline comparison | Baseline scores are reported | Both baselines recorded | Pass |
| QA-10 | Valid API request | Returns category, severity, and confidence | Not tested | Pending |
| QA-11 | Missing or empty title | Returns HTTP 400 | Not tested | Pending |
| QA-12 | API response time | Under 500 ms | Not tested | Pending |
| QA-13 | Authorized network traffic | Web pod can access service | Not tested | Pending |
| QA-14 | Unauthorized network traffic | Unauthorized pod is blocked | Not tested | Pending |
| QA-15 | Memory limits | Combined added limits under 512Mi | Not tested | Pending |
| QA-16 | Docker image size | Image under 600 MB | Not tested | Pending |
| QA-17 | Advisory predictions | Response indicates advisory only | Not tested | Pending |
| QA-18 | Unfamiliar ticket wording | Predictions and errors are documented | Not tested | Pending |
| QA-19 | Non-root container | Service runs as a non-root user | Not tested | Pending |

## Initial Model Results

Category model:
- Baseline accuracy: 19.1%
- Model accuracy: 100%
- Macro F1: 1.0000

Severity model:
- Baseline accuracy: 34.7%
- Model accuracy: 97%
- Macro F1: 0.9701

## Limitations

The models were trained using fake data with
predefined sentence patterns. High accuracy does not
guarantee accurate predictions on real support tickets.

Some severity labels were intentionally changed to
introduce label noise.

Additional testing with unfamiliar ticket titles will
be performed to evaluate model limitations.

## Evidence

- capstone/ml-ai/dataset.csv
- capstone/ml-ai/metrics.json
- capstone/ml-ai/evidence/environment-check.txt
- capstone/ml-ai/evidence/reproducibility.txt

## Current Status

The dataset generation and initial model evaluation
tests have passed. Deployment, security, performance,
and resource tests will be completed during the
remaining weeks of the capstone.

## Sign-Off

Author: Nikka
Tester: Nikka
Status: Initial QA draft
