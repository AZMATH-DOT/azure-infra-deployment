# Dockerfile for ML Model
FROM mcr.microsoft.com/azureml/base:intelmpi2018.3-ubuntu18.04

# Install Python and dependencies
RUN apt-get update && apt-get install -y \
    python3.8 \
    python3-pip \
    nginx \
    && rm -rf /var/lib/apt/lists/*

# Set working directory
WORKDIR /app

# Copy requirements
COPY requirements.txt .

# Install Python packages
RUN pip3 install --no-cache-dir -r requirements.txt \
    && pip3 install \
    azureml-sdk \
    inference-schema \
    numpy \
    pandas \
    scikit-learn \
    onnxruntime

# Copy model and scoring script
COPY model.pkl .
COPY score.py .

# Copy nginx configuration
COPY nginx.conf /etc/nginx/sites-available/default

# Expose port
EXPOSE 5001

# Start services
CMD service nginx start && \
    gunicorn --bind=0.0.0.0:5001 --workers=4 score:app
