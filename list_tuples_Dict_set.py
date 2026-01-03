#list 
cars = ["Audi", "Voxwagen", "Mclaren"]
cars.append("toyota")
print(cars)
cars.remove("Mclaren")
print(cars)
print(cars[1])

#tuples
dimensions = (200, 50)
for dimension in dimensions:
    print(dimension)
    
#Dictionary    
Grade = {"Alex": 78,
         "Brenda": 85,
         "Charles": 92,
         "Diana": 67,
         "Eric": 88}
average = sum(Grade.values()) / len(Grade)
print(average)
for student, score in Grade.items():
    if score >= average:
        print(f"{student} scored above or equal to average with a score of {score}.")
    else:
        print(f"{student} scored below average with a score of {score}.")

unique_numbers = set()

while True:
    user_input = input("Enter a number ")

    if user_input.lower() == "q":
        break
    else:
        unique_numbers.add(user_input)

print("Unique numbers entered:", unique_numbers)

import numbers

def clean_samples(samples):
    clean_samples = []

    for sample in samples:
        if sample == 0:
            break
        if not isinstance(sample, numbers.Number):
            continue
        clean_samples.append(sample)

    return clean_samples


def extract_features(samples):
    features = set()

    for sample in samples:
        for feature in sample.get("features", []):
            features.add(feature)

    return features

def build_model_config(name, n_estimators, seed):
    config = tuple()
    config = {
        "model_name": name,
        "n_estimators": n_estimators,
        "random_seed": seed
    }
    return config
