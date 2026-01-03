import os 
import requests
from dotenv import load_dotenv
import time

load_dotenv()  # loads .env file
api_key = os.getenv("API_KEY")
print(api_key)      
#pagination 
def fetch_all_pages(url, headers, retries=3):
    results = []
    pages = 1
    delay = 1
    while True:
        responce = requests.get(url, params={"page": pages}, headers=headers)
        responce.raise_for_status()
        data = responce.json()
        if not data:
            break
        results.extend(data)
        pages += 1
        
    for _ in range():
        if responce.status_code ==429:
            time.sleep(delay)
            delay *= 2 
        else:
            responce.raise_for_status()
            return responce.json() 
    return results
url = "https://jsonplaceholder.typicode.com/users"
print(fetch_all_pages(url, headers={"Authorization": f"Bearer {api_key}"}))

    