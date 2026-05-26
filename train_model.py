import pandas as pd
import numpy as np
import logging
import joblib
from pathlib import Path
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

DATA_PATH = Path('dataset/coffee_sales.csv')
MODEL_PATH = Path('saved_models/sales_model.pkl')
ENCODER_PATH = Path('saved_models/encoders.pkl')

try:
    logging.info('Loading coffee sales dataset...')
    data = pd.read_csv(DATA_PATH)

    required_columns = ['date', 'product', 'weather', 'customers', 'weekend', 'sales_quantity', 'revenue']
    missing = [col for col in required_columns if col not in data.columns]
    if missing:
        raise ValueError(f'Missing required columns: {missing}')

    data['date'] = pd.to_datetime(data['date'], errors='coerce')
    data = data.dropna(subset=['date'])
    data['day'] = data['date'].dt.day
    data['month'] = data['date'].dt.month
    data['day_of_week'] = data['date'].dt.dayofweek

    product_encoder = LabelEncoder()
    weather_encoder = LabelEncoder()
    data['product_encoded'] = product_encoder.fit_transform(data['product'].astype(str))
    data['weather_encoded'] = weather_encoder.fit_transform(data['weather'].astype(str))

    if 'unit_price' not in data.columns:
        data['unit_price'] = data['revenue'] / data['sales_quantity'].replace(0, np.nan)
        data['unit_price'] = data['unit_price'].fillna(data['unit_price'].median())

    numeric_cols = ['customers', 'weekend', 'unit_price', 'sales_quantity', 'revenue']
    for col in numeric_cols:
        data[col] = pd.to_numeric(data[col], errors='coerce')
        data[col] = data[col].fillna(data[col].median())

    features = ['product_encoded', 'weather_encoded', 'customers', 'weekend', 'unit_price', 'day', 'month', 'day_of_week']
    X = data[features]
    y = data['sales_quantity']

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    model = RandomForestRegressor(n_estimators=150, random_state=42, max_depth=12)
    model.fit(X_train, y_train)

    predictions = model.predict(X_test)
    mae = mean_absolute_error(y_test, predictions)
    rmse = np.sqrt(mean_squared_error(y_test, predictions))
    r2 = r2_score(y_test, predictions)

    print('Model Evaluation Metrics')
    print(f'MAE: {mae:.2f}')
    print(f'RMSE: {rmse:.2f}')
    print(f'R2 Score: {r2:.4f}')

    MODEL_PATH.parent.mkdir(exist_ok=True)
    joblib.dump(model, MODEL_PATH)
    joblib.dump({'product_encoder': product_encoder, 'weather_encoder': weather_encoder, 'features': features}, ENCODER_PATH)
    logging.info('Model and encoders saved successfully.')

except Exception as error:
    logging.exception('Training failed')
    raise error
