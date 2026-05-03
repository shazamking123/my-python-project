def calculate_grade(score):
    if 50 <= score <= 100:
        # print("You passed")
        return "You passed"
    elif 0 <= score <50:
        # print("You Failed")
        return "You Failed"
