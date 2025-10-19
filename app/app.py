from prometheus_client import Counter, Histogram, generate_latest
from flask import Flask, request
import time
import random

app = Flask(__name__)

REQUEST_COUNT = Counter('app_requests_total', 'Total number of requests', ['method', 'endpoint'])
REQUEST_LATENCY = Histogram('app_request_latency_seconds', 'Request latency (s)', ['endpoint'])

@app.before_request
def before_request():
    REQUEST_COUNT.labels(request.method, request.path).inc()

@app.route('/')
def index():
    time.sleep(random.uniform(0.1, 0.5))
    return "👋 Hello from the Flask app!"

@app.route('/metrics')
def metrics():
    return generate_latest(), 200, {'Content-Type': 'text/plain'}

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000)
