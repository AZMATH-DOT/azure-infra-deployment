from flask import Flask, request, jsonify
import pandas as pd
import joblib
import json
import os

app = Flask(__name__)

# Load model
# Note: In a real scenario, make sure 'model.pkl' exists or handle its absence gracefully.
model_path = os.path.join(os.getcwd(), 'model.pkl')
try:
    model = joblib.load(model_path)
except FileNotFoundError:
    print(f"Warning: Model file not found at {model_path}. Scoring will fail.")
    model = None

@app.route('/score', methods=['POST'])
def score():
    if model is None:
        return jsonify({'error': 'Model not loaded', 'status': 'error'}), 500

    try:
        # Get data from request
        data = request.get_json()
        
        # Convert to DataFrame
        input_data = pd.DataFrame(data['data'])
        
        # Make prediction
        predictions = model.predict(input_data)
        
        # Return results
        return jsonify({
            'predictions': predictions.tolist(),
            'status': 'success'
        })
    except Exception as e:
        return jsonify({
            'error': str(e),
            'status': 'error'
        }), 400

@app.route('/health', methods=['GET'])
def health():
    return jsonify({'status': 'healthy'}), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001)
