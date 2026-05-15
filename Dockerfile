# Dockerfile for Project Onboarding Analyzer
# Uses a slim Python image and runs the Flask app on port 5000.
FROM python:3.12-slim

WORKDIR /app

# Copy dependencies first to leverage Docker layer caching
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code and templates
COPY . ./

EXPOSE 5000

# Ensure Flask listens on all network interfaces
ENV FLASK_APP=main.py
ENV FLASK_RUN_HOST=0.0.0.0
ENV FLASK_RUN_PORT=5000

CMD ["flask", "run", "--host=0.0.0.0", "--port=5000"]
