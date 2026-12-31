# Basic if/else statement script

#age = int(input("Enter your age: "))
#section_pass = input("Do you have a VIP ticket? (yes/no): ").lower()

#if age >= 18 and section_pass == "yes":
 #   print("Access granted to the VIP section !!!")
#elif age >= 18:
 #   print("Access granted to the general section !!!")
#else:
 #   print("Access denied !!!")

#LISTS
courses = ["History", "Math", "Physics", "CompSci"]
courses.append("Geo")
print(courses) #['History', 'Math', 'Physics', 'CompSci', 'Geo']

courses.insert(2, "LifeSci") #['History', 'Math', 'LifeSci', 'Physics', 'CompSci', 'Geo']
print(courses)

courses.remove("Geo")
print(courses) #['History', 'Math', 'LifeSci', 'Physics', 'CompSci']

courses.pop()
print(courses) #['History', 'Math', 'LifeSci', 'Physics']

popped = courses.pop(0)
print(courses) #['Math', 'LifeSci', 'Physics']
print(popped) #History

courses1 = ["MathLit", "Psych", "Acc"]
courses.extend(courses1)
print(courses) #['Math', 'LifeSci', 'Physics', 'MathLit', 'Psych', 'Acc']

print(len(courses)) #6

courses.reverse()
print(courses) #['Acc', 'Psych', 'MathLit', 'Physics', 'LifeSci', 'Math']

courses.sort()
print(courses) #['Acc', 'LifeSci', 'Math', 'MathLit', 'Physics', 'Psych']

courses.sort(reverse=True)
print(courses) #['Psych', 'Physics', 'MathLit', 'Math', 'LifeSci', 'Acc']

for course in courses:
    print(course) #prints above in list

for index, course in enumerate(courses):
    print(index, course) #index and course  

for index, course in enumerate(courses, start=1):
    print(index, course) #starts at index one instead of 0

#if you want your list to be printed as a string
courses_str = ", ".join(courses) #want them separated by a comma and whitespace
print(courses_str)

#turning string to list
new_list = courses_str.split(", ") #split by ", "
print(new_list)

#TUPLES
#immutable, ()
#if you need something you can modify, use a list
#if you want something you can loop through and just access, use a tuple

#SET
#unordered and have no duplicates
#{}
#can determine what values shared or not shared with other sets
cs_courses = {"History", "Math", "Physics", "CompSci", "Math"}
print(cs_courses) #order changes every time it's run, because sets do not care about order
    #bcz one of the main uses is to either test if value is part of it and to remove large duplicate values because they get rid of them
    #see how it removed the second Math
print("Math" in cs_courses) #boolean, True
    #can be done with Lists and Tuples, but sets are optimised for this

art_courses = {"History", "Math", "Art"}

#what courses do they have in common, not and combine
print(cs_courses.intersection(art_courses)) #{'Math', 'History'}
print(cs_courses.difference(art_courses)) #{'Physics', 'CompSci'}
print(cs_courses.union(art_courses)) #{'Physics', 'CompSci', 'Math', 'History', 'Art'}

#Empty Ones
empty_list = []
empty_list = list()

empty_tuple = ()
empty_tuple = tuple()

empty_set = set() #can't empty_set = {} because that makes dictionary

#Dictionary
student = {"name": "John", "age": 25, "courses":["Math", "CompSci"]}
print(student["name"]) #John
print(student["courses"]) #['Math', 'CompSci']
print(student["courses"][0]) #Math
print(student.get("phone", "Not found")) #will produce "Not found" if key is nonexistant

#adding key
student["phone"] = "555-5555"
#updating items in keys
student["name"] = "Bobby" #replaces John
print(student)
student.update({"name": "Jane", "age": 26, "city":"Durban"})
print(student)
#deleting key
del student["age"]
print(student)
city = student.pop("city")
print(student)
print(city)

#number of keys
print(len(student)) #3
#to see keys
print(student.keys()) #dict_keys(['name', 'courses', 'phone'])
#to see values
print(student.values()) #dict_values(['Jane', ['Math', 'CompSci'], '555-5555'])
#to see keys & values
print(student.items()) #dict_items([('name', 'Jane'), ('courses', ['Math', 'CompSci']), ('phone', '555-5555')])

#to look through keys
for key in student:
    print(key) #prints keys as list

#to look through keys and values
for key, value in student.items():
    print(key, value) #name Jane etc.