import flask
import numpy as np
import joblib
import logging
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

app = flask.Flask(__name__)
logging.basicConfig(level=logging.INFO)

MODEL_PATH = BASE_DIR / 'saved_models' / 'sales_model.pkl'
ENCODER_PATH = BASE_DIR / 'saved_models' / 'encoders.pkl'
model = joblib.load(MODEL_PATH)
metadata = joblib.load(ENCODER_PATH)
product_encoder = metadata['product_encoder']
weather_encoder = metadata['weather_encoder']

@app.route('/')
def home():
    return flask.render_template('index.html', prediction_text=None)

@app.route('/health')
def health():
    return flask.jsonify({'status': 'healthy', 'service': 'smart-coffee-sales-predictor'})

def make_prediction(payload):
    product = payload.get('product', 'Latte')
    weather = payload.get('weather', 'Pleasant')
    customers = float(payload.get('customers', 150))
    weekend = int(payload.get('weekend', 0))
    unit_price = float(payload.get('unit_price', 150))
    day = int(payload.get('day', 15))
    month = int(payload.get('month', 6))
    day_of_week = int(payload.get('day_of_week', 3))

    if product not in product_encoder.classes_:
        product = product_encoder.classes_[0]
    if weather not in weather_encoder.classes_:
        weather = weather_encoder.classes_[0]

    product_encoded = product_encoder.transform([product])[0]
    weather_encoded = weather_encoder.transform([weather])[0]

    features = np.array([[product_encoded, weather_encoded, customers, weekend, unit_price, day, month, day_of_week]])
    predicted_quantity = float(model.predict(features)[0])
    predicted_revenue = predicted_quantity * unit_price
    return predicted_quantity, predicted_revenue

@app.route('/predict', methods=['POST'])
def predict():
    try:
        prediction, revenue = make_prediction(flask.request.form)
        return flask.render_template('index.html', prediction_text=f'Predicted Sales Quantity: {prediction:.2f} cups | Estimated Revenue: ₹{revenue:.2f}')
    except Exception as error:
        logging.exception('Prediction failed')
        return flask.render_template('index.html', prediction_text=f'Prediction failed: {error}')

@app.route('/api/predict', methods=['POST'])
def api_predict():
    try:
        prediction, revenue = make_prediction(flask.request.get_json(force=True))
        return flask.jsonify({'predicted_sales_quantity': prediction, 'estimated_revenue': revenue})
    except Exception as error:
        return flask.jsonify({'error': str(error)}), 400

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
