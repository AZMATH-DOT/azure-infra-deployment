from prometheus_client import Counter, Histogram, Gauge, generate_latest
from flask import Response
import time

# Define metrics
REQUEST_COUNT = Counter('http_requests_total', 'Total HTTP Requests', ['method', 'endpoint', 'status'])
REQUEST_LATENCY = Histogram('http_request_duration_seconds', 'HTTP request latency', ['endpoint'])
MODEL_INFERENCE_TIME = Histogram('model_inference_seconds', 'Model inference time')
ACTIVE_CONNECTIONS = Gauge('active_connections', 'Number of active connections')

# Decorator to track metrics
def track_metrics(func):
    def wrapper(*args, **kwargs):
        start_time = time.time()
        # In a real app, status and method would be dynamic
        REQUEST_COUNT.labels(method='POST', endpoint='/predict', status='200').inc()
        
        result = func(*args, **kwargs)
        
        latency = time.time() - start_time
        REQUEST_LATENCY.labels(endpoint='/predict').observe(latency)
        
        return result
    return wrapper

# Note: This file would typically be imported by score.py or similar
# For demonstration, we can add a route if this was the main app file
# or use it as a module.

# Example route integration if this module was used in score.py:
# @app.route('/metrics')
# def metrics():
#    return Response(generate_latest(), mimetype='text/plain')
