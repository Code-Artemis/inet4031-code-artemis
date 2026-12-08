FROM python:3.14-slim

WORKDIR /app

# Install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the trained machine learning models
COPY --chmod=644 category_model.joblib .
COPY --chmod=644 severity_model.joblib .

# Copy the Flask application
COPY --chmod=644 service/app.py service/app.py

# Allow access to the service directory
RUN chmod 755 /app/service

# Create a non-root user
RUN useradd --uid 10001 --create-home mluser
USER 10001

# Expose the inference service port
EXPOSE 5001

# Start the Flask service
CMD ["python", "service/app.py"]
