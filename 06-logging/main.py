import requests
import logging
import time
import pandas as pd

url = "https://jsonplaceholder.typicode.com/users"

logging.basicConfig(
    filename = "logs/log.txt",
    filemode = "a",
    format = "%(asctime)s - %(levelname)s - %(message)s",
    level = logging.INFO
)

data = None
max_retries = 3

for attempt in range(max_retries):
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
        logging.info(f"Fetched {len(data)} records Successfully. Status Code: {response.status_code}")
        break

    except requests.exceptions.RequestException as e:
        logging.error(f"retrying request{attempt + 1}/{max_retries}... Failed: [{type(e).__name__}]")
        time.sleep(3)
        if attempt == max_retries -1:
            logging.critical("Max retries reached. Program stopped.")

if data:
    df = pd.DataFrame(data)
    df.to_csv("data/raw_data.csv", index=False)
    logging.info("CSV file saved successfully")