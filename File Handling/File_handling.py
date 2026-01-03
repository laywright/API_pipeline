import os
try:
    with open("Example.txt","r") as f:
        content = f.read()
        print(content)
except FileNotFoundError:
    print("File not found. Please check the file path.")
    
    
# Working with JSON files
import json
try:
    with open ("data.json", "r") as f:
        data = json.load(f)
        print(data)
except FileNotFoundError:
    print("JSON file not found. Please check the file path.")
    
#Writong JSON files
import json
try:
    data_to_write = {"name": "John", "age": 30, "city": "New York"}
    with open ("output.json", "w") as f:
        json.dump(data_to_write, f, indent=4)
except FileNotFoundError:
    print("JSON file not found. Please check the file path.")
 

import os
from dotenv import load_dotenv

load_dotenv()  # loads .env file

api_key = os.getenv("API_KEY")
print(api_key)


import requests
        
response = requests.get("https://jsonplaceholder.typicode.com/users")

print(response.status_code)
print(response.json())
