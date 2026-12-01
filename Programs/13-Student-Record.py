# Students Record Mgmt System


students = {
    101: {"name": "Amit", "marks": 85},
    102: {"name": "Priya", "marks": 90},
    103: {"name": "Rahul", "marks": 72}
}

students[104] = {"name" : "Neha", "marks": 88}

students[103]["marks"]=82

print(students)

for student_id, student in students.items():

    if student["marks"] >= 75:
        result = "Pass"

    else:
        result = "Fail"

    print(
        student_id,
        student["name"],
        student["marks"],
        result
    )

