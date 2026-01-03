def process_data(numbers, stop_value=0):
    result = []
    for num in numbers:
        if num == stop_value:
            break
        if not isinstance(num, int):
            continue
        result.append(num * num)
    return result

import numbers
def filter_students(students, min_score=75):
    valid_scores = {}
    for student in students:
        score = student.get("score")
        if score ==0:
            break
        if isinstance(score, numbers.Number):
            continue
        if score >= min_score:
             score[student["name"]] = score
    return valid_scores

def format_names(names, start_index=0):
    indexed_names_list = []
    for index, name in enumerate(names, start=start_index):
        indexed_names_list.append(f"{index}: {name}")
    return indexed_names_list