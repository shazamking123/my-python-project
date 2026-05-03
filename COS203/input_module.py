import logic_module,output_logic
def get_student_data():
    name = input("Enter student name: ")
    score = float(input("Enter student score: "))
    user_status = logic_module.calculate_grade(score)
    user_grade = output_logic.display_results(name,score)
    return user_status


