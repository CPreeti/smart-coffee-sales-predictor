# Smart Coffee Sales Predictor

A university-ready Task 7 source-code project for an end-to-end Machine Learning workflow with Flask, monitoring, Docker, Jenkins CI/CD, and AWS deployment guidance.

## Dataset

The included `dataset/coffee_sales.csv` is a Kaggle-style coffee shop sales dataset sample based on the structure of common Kaggle coffee shop sales datasets. You can replace it with a real Kaggle coffee shop sales CSV if it contains equivalent sales/date/product fields.

## Features

- Predicts coffee sales quantity
- Estimates daily revenue
- Flask web UI
- REST API endpoint
- Monitoring script using `psutil` and `requests`
- Dockerfile
- Jenkins declarative pipeline
- AWS EC2 deployment commands

## Setup

```bash
pip install -r requirements.txt
python train_model.py
python app.py
```

Open:

```text
http://127.0.0.1:5000
```

## API Usage

```bash
curl -X POST http://127.0.0.1:5000/api/predict \
-H "Content-Type: application/json" \
-d '{"product":"Latte","weather":"Pleasant","customers":180,"weekend":1,"unit_price":150,"day":15,"month":6,"day_of_week":5}'
```

## Monitoring

```bash
python monitor.py
```

## Docker

```bash
docker build -t smart-coffee-sales-predictor .
docker run -p 5000:5000 smart-coffee-sales-predictor
```

## GitHub Push

```bash
git init
git add .
git commit -m "Smart Coffee Sales Predictor"
git branch -M main
git remote add origin https://github.com/your-username/smart-coffee-sales-predictor.git
git push -u origin main
```

## AWS EC2 Deployment

```bash
sudo apt update
sudo apt install docker.io git -y
sudo systemctl start docker
sudo systemctl enable docker
git clone https://github.com/your-username/smart-coffee-sales-predictor.git
cd smart-coffee-sales-predictor
docker build -t smart-coffee-sales-predictor .
docker run -d -p 5000:5000 smart-coffee-sales-predictor
```

Security group: allow inbound TCP port `5000` from your IP for testing.

## Folder Structure

```text
smart-coffee-sales-predictor/
├── app.py
├── train_model.py
├── monitor.py
├── requirements.txt
├── Dockerfile
├── Jenkinsfile
├── README.md
├── dataset/coffee_sales.csv
├── saved_models/sales_model.pkl
├── saved_models/encoders.pkl
├── templates/index.html
├── static/style.css
├── logs/monitoring.log
├── notebooks/exploratory_analysis.ipynb
└── screenshots/sample_outputs/
```
