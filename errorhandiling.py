import numbers

def safe_extract_profiles(api_response):
    clean_profiles = []

    for item in api_response.get("data", []):
        try:
            profile = item["profile"]
            if not isinstance(profile, dict):
                continue
            for value in profile.values():
                if not isinstance(value, numbers.Number):
                    raise ValueError("Non-numeric value found")
            if profile.get("age") == 0:
                break

            clean_profiles.append(profile)

        except (KeyError, TypeError, ValueError):
            continue

    return clean_profiles
