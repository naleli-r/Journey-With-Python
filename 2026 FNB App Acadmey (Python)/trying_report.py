#Grade Report
students = [{"name":"Thabo",
             "marks":[80,70,75]},
            {"name":"Siya",
             "marks":[90,83,60]},
            {"name":"Palesa",
             "marks":[93,87,96]},
            {"name":"Rethabile",
             "marks":[78,80,79]},
            {"name":"Susan",
             "marks":[87,82,91]}
            ]

for student in students:
    average = sum(students["marks"])/3

    #Status
    if average >= 50:
        status = "Pass"
    else:
        status = "Fail"

    #Grade
    if average >= 80:
        grade = "A"
    elif 70 < average <79:
        grade = "B"
    elif 60 < average <69:
        grade = "C"
    elif 50 < average <59:
        grade = "D"
    else:
        grade = "F"

    results = []