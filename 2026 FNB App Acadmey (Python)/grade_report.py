#Grade Report
students = [{"name":"Thabo",
             "maths":80,
             "english":70,
             "science":75},
            {"name":"Siya",
             "maths":87,
             "english":90,
             "science":78},
            {"name":"Palesa",
             "maths":86,
             "english":73,
             "science":77},
            {"name":"Rethabile",
             "maths":84,
             "english":86,
             "science":79},
            {"name":"Susan",
             "maths":87,
             "english":80,
             "science":72}
            ]
results = [] #dictionaries in it will come later
class_average = 0
highest_mark = students[0]["maths"]
lowest_mark = students[0]["maths"]
total_average = 0

for student in students:
    average = (
        student["maths"]+
        student["english"]+
        student["science"]) /3
    total_average += average

    #Grade
    if average >= 80:
        grade = "A"
    elif average >= 70: #changed from 70 < average < 79 to account for floats above 79 (79.7)
        grade = "B"
    elif average >=60:
        grade = "C"
    elif average >= 50:
        grade = "D"
    else:
        grade = "F"
    #Status
    if average >= 50:
        status = "Pass"
    else:
        status = "Fail"

    results.append({
                    "name": student["name"],
                    "average": round(average, 2),
                    "grade": grade,
                    "status": status
                    })
    #student's marks
    marks = [
        student["maths"],
        student["english"],
        student["science"]]
    
    for mark in marks:
        if mark > highest_mark:
           highest_mark = mark
        if mark < lowest_mark:
           lowest_mark = mark

class_average = round(total_average/5,2)

print("GRADE REPORT")
print("=" * 75)

print(f"{"Name":<10}{"Maths":<10}{"English":<10}{"Science":<10}{"Average":<10}{"Grade":<10}{"Status":<10}")
print("-" * 75)

for student, result in zip(students, results): #zip() allows me to combine the 2 lists

    print(
        f"{student["name"]:<10}"
        f"{student["maths"]:<10}"
        f"{student["english"]:<10}"
        f"{student["science"]:<10}"
        f"{result["average"]:<10}"
        f"{result["grade"]:<10}"
        f"{result["status"]:<10}"
    )
print("=" * 75)

print("CLASS REPORT")
print("-" * 75)

data1 = [["Class Average", class_average], ["Highest Mark", highest_mark], ["Lowest Mark", lowest_mark]]
for variable, value in data1:
    print(f"{variable:<30}{value:<30}")
print("-" * 75)

while True:
    searched = input("Enter the name you are searching for (or Quit): ").title()
    if searched == "Quit":
        break
    for student in students:
        if student["name"] == searched:
            print(student)
        