import os
from dotenv import load_dotenv
import requests
load_dotenv()  # loads .env file

api_key = os.getenv("API_KEY")
print(api_key)


def fetch_all_pages(url, headers):
    results = []
    page = 1

    while True:
        response = requests.get(url, params={"page": page}, headers=headers)
        response.raise_for_status()

        data = response.json()
        if not data:
            break

        results.extend(data)
        page += 1

    return results

import time

def safe_request(url, headers, retries=3):
    delay = 1
    for _ in range(retries):
        response = requests.get(url, headers=headers)
        if response.status_code == 429:
            time.sleep(delay)
            delay *= 2
        else:
            response.raise_for_status()
            return response.json()
    return []
url = "https://jsonplaceholder.typicode.com/users"
print(safe_request(url, headers={"Authorization": f"Bearer {api_key}"}))
