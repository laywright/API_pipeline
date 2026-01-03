import numbers


fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(fruit)
    
scores = {"Alice": 90, "Bob": 75, "Cathy": 88}

for name, score in scores.items():
    print(name, score)

students = [
    {"name": "Alex", "scores": [80, 85, 90]},
    {"name": "Brian", "scores": [70, 75, 72]}
]

for student in students:
    print("Name:", student["name"])
    for score in student["scores"]:
        print("Score:", score)
    average_score = sum(student["scores"]) / len(student["scores"])
    print("Average Score:", average_score)


def process_numbers(numbers):
    numbers = [2, 3, "x", 4, None, 5, 0, 7]
    result = []

    for num in numbers:

        if num == 0:
            break
        if not isinstance(num, int):
            continue
        result.append(num * num)

    return result
numbers = [2, 3, "x", 4, None, 5, 0, 7]
print(process_numbers(numbers))

import numbers
def valid_scores(students):
    valid_scores = []
    for student in students:
        score = student["score"]
        if isinstance(score, numbers.Number) and score > 0:
            valid_scores.append(score)
    return valid_scores
students = [
    {"name": "Alex", "score": 85},
    {"name": "Brian", "score": None},
    {"name": "Cathy", "score": 90},
    {"name": "Diana", "score": "N/A"},
    {"name": "Eric", "score": 78},
    {"name": "Faith", "score": 0},
    {"name": "George", "score": 88},
]
print(valid_scores(students))


def indexed_names(names):
    indexed_names_list = []
    for index, name in enumerate(names):
        indexed_names_list.append(f"{index}: {name}")
    return indexed_names_list

names = ["Alex", "Brian", "Cathy"]
for index, name in enumerate(names):
    print(index, name)
    
    
    # TASK 1 — process_numbers
def process_numbers(numbers):
    result = []
    for num in numbers:
        if num == 0:
            break
        if not isinstance(num, int):
            continue
        result.append(num * num)
    return result

# Example usage:
numbers = [2, 3, "x", 4, None, 5, 0, 7]
print(process_numbers(numbers))  # Output: [4, 9, 16, 25]


# TASK 2 — valid_scores
import numbers as num_module

def valid_scores(students):
    result = {}
    for student in students:
        score = student["score"]
        if not isinstance(score, num_module.Number):
            continue
        if score == 0:
            break
        result[student["name"]] = score
    return result

# Example usage:
students = [
    {"name": "Alex", "score": 85},
    {"name": "Brian", "score": None},
    {"name": "Cathy", "score": 90},
    {"name": "Diana", "score": "N/A"},
    {"name": "Eric", "score": 78},
    {"name": "Faith", "score": 0},
    {"name": "George", "score": 88},
]
print(valid_scores(students))  # Output: {'Alex': 85, 'Cathy': 90, 'Eric': 78}


# TASK 3 — indexed_names
def indexed_names(names):
    return [f"{i}: {name}" for i, name in enumerate(names)]

# Example usage:
names = ["Alex", "Brian", "Cathy", "Diana"]
print(indexed_names(names))  # Output: ['0: Alex', '1: Brian', '2: Cathy', '3: Diana']
