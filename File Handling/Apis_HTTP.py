import requests

def fetch_users(url):
    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        data = response.json()

        if not isinstance(data, list):
            raise ValueError("Unexpected response format")

        return data

    except requests.exceptions.Timeout:
        print("Request timed out")
    except requests.exceptions.HTTPError as e:
        print("HTTP error:", e)
    except ValueError as e:
        print("Data error:", e)
    except Exception as e:
        print("Unexpected error:", e)

    return []
url = "https://jsonplaceholder.typicode.com/users"

users = fetch_users(url)
for user in users:
    print(f"id: {user['id']}, Name: {user['name']}, Email: {user['email']}, City: {user['address']['city']}")
    
