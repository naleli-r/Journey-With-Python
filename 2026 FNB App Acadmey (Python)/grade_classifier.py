#collect learner's information
name = input("Enter your name: ")
subject1 = float(input("Enter your marks for your first subject: "))
subject2 = float(input("Enter your marks for your second subject: "))
subject3 = float(input("Enter your marks for your third subject: "))
average = (subject1+subject2+subject3)/3

grade = " "
status = " "
flag = " " 

#Grade
if average >= 50:
    status = "Pass"
else:
    status = "Fail"

#Status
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

#formatted report card
heading = ["Subject", "Mark"]
data = [["Subject 1", subject1], ["Subject 2", subject2], ["Subject 3", subject3]]
data1 = [["Average", round(average, 2)], ["Grade", grade], ["Status", status]]
print(f"Report card for: {name.title()}")
print(f"{heading[0]:<17}{heading[1]:<15}")
print("-" * 40)

for subject, mark in data:
    print(f"{subject:<17}{mark:<15}")
print("-" * 40)

if average > 40: 
    flag = "No need for intervention"
else:
    flag ="Needs intervention"

for variable, value in data1:
    print(f"{variable:<17}{value:<15}")

print(flag)
print("-" * 40)