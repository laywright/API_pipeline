def unique_numbers(numbers):
    return set(numbers)
numbers = [1, 2, 2, 3, 4, 4, 5]
print(unique_numbers(numbers)) 

def format_coordinates(point):
    return f"x = {point[0]}, y = {point[1]}"
point = (10, 20)
print(format_coordinates(point))

def top_students(students, threshold):
    return [student["name"] for student in students if student["score"] >= threshold]

students = [
    {"name": "Alex", "score": 85},
    {"name": "Brian", "score": 72},
    {"name": "Cathy", "score": 90},
]

threshold = 80
print(top_students(students, threshold))
