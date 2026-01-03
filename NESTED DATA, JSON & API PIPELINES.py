import numbers
def extract_profiles(api_response):
    clean_profiles = []

    for item in api_response.get("data", []):
        # Ensure item is a dictionary
        if not isinstance(item, dict):
            continue

        profile = item.get("profile", {})

        age = profile.get("age")

        # Stop if age is 0
        if age == 0:
            break

        # Ensure age is a valid number
        if not isinstance(age, numbers.Number):
            continue
        if not isinstance(profile.get("bp"), numbers.Number):
            continue

        clean_profiles.append(item)

    return clean_profiles


def flatten_profiles(profiles):
    flattened = []

    for item in profiles:
        profile = item.get("profile", {})
        flat_item = {
            "id": item.get("id"),
            "age": profile.get("age"),
            "bp": profile.get("bp")
        }
        flattened.append(flat_item)

    return flattened

def build_schema(profiles):
    schema = set()
    for item in profiles:
        schema.update(item.keys())
    return tuple(schema)
