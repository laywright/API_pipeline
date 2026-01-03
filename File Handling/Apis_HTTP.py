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
    
import requests
import logging

logging.basicConfig(level=logging.INFO)

URL = "https://jsonplaceholder.typicode.com/users"


def fetch_users(url):
    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status()

        data = response.json()
        if not isinstance(data, list):
            raise ValueError("Unexpected response format")

        return data

    except requests.exceptions.Timeout:
        logging.error("Request timed out")
    except requests.exceptions.HTTPError as e:
        logging.error(f"HTTP error: {e}")
    except ValueError as e:
        logging.error(f"Data error: {e}")
    except Exception as e:
        logging.error(f"Unexpected error: {e}")

    return []


def validate_user(user):
    try:
        if not isinstance(user.get("name"), str) or not user["name"]:
            return False
        if "@" not in user.get("email", ""):
            return False
        if not isinstance(user.get("address", {}).get("city"), str):
            return False
        return True
    except Exception:
        return False


def transform_user(user):
    return {
        "id": user["id"],
        "email_length": len(user["email"]),
        "city": user["address"]["city"]
    }


def main():
    raw_users = fetch_users(URL)
    clean_users = []

    for user in raw_users:
        if validate_user(user):
            clean_users.append(transform_user(user))
        else:
            logging.warning(f"Invalid user skipped: {user.get('id')}")

    for user in clean_users:
        print(user)


if __name__ == "__main__":
    main()
