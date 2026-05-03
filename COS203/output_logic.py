def display_results(name, score, grade=""):
    if score >= 70:
        grade = "A"
    elif 60 <= score <= 69:
        grade = "B"
    else:
        grade = "C"
    print(f"Name: {name} \nScore: {score}\nGrade: {grade}")
    return grade
