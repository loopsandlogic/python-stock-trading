import requests
import os
import json
from dotenv import load_dotenv
import csv
load_dotenv()



POLYGON_API_KEY = os.getenv("POLYGON_API_KEY")

URL = f"https://api.polygon.io/v3/reference/tickers?market=stocks&active=true&order=asc&limit=1000&sort=ticker&apiKey={POLYGON_API_KEY}"

TICKERS = []

while URL != "":
    RESPONSE = requests.get(f"{URL}&apiKey={POLYGON_API_KEY}")
    if RESPONSE.status_code == 200:
        DATA = RESPONSE.json()
        TICKERS.extend(DATA["results"])
        URL = DATA["next_url"]
    else:
        break


example_ticker = {'ticker': 'HTD'
                  , 'name': 'John Hancock Tax-Advantaged Dividend Income Fund'
                  , 'market': 'stocks'
                  , 'locale': 'us'
                  , 'primary_exchange': 'XNYS'
                  , 'type': 'FUND'
                  , 'active': True
                  , 'currency_name': 'usd'
                  , 'cik': '0001260041'
                  , 'composite_figi': 'BBG000BLQ378'
                  , 'share_class_figi': 'BBG001S98632'
                  , 'last_updated_utc': '2025-09-26T06:06:19.270135208Z'
                  }
# Write TICKERS to CSV file with header as example_ticker keys

csv_filename = "tickers.csv"
# Delete the CSV file if it exists
if os.path.exists(csv_filename):
    os.remove(csv_filename)
header = list(example_ticker.keys())
with open(csv_filename, mode="w", newline="") as csvfile:
    writer = csv.DictWriter(csvfile, fieldnames=header)
    writer.writeheader()
    for ticker in TICKERS:
        row = {key: ticker.get(key, "") for key in header}
        writer.writerow(row)
