import psutil
import requests
import time
import logging
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
LOG_DIR = BASE_DIR / 'logs'
LOG_DIR.mkdir(exist_ok=True)

logging.basicConfig(filename=LOG_DIR / 'monitoring.log', level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
APP_URL = 'http://127.0.0.1:5000/health'

while True:
    try:
        response = requests.get(APP_URL, timeout=5)
        cpu = psutil.cpu_percent(interval=1)
        memory = psutil.virtual_memory().percent
        running = any('python' in (p.info.get('name') or '').lower() for p in psutil.process_iter(['name']))
        logging.info(f'Health={response.status_code}, CPU={cpu}%, Memory={memory}%, PythonProcessRunning={running}')
        if response.status_code != 200 or cpu > 90 or memory > 95 or not running:
            logging.warning('Warning: service health/resource issue detected')
    except Exception as error:
        logging.error(f'Monitoring error: {error}')
    time.sleep(10)
