#user's personal information
first_name = input("First name: ")
last_name = input("Surname: ")
age = int(input("Age: "))
fav_no = float(input("Favourite number: "))

#concatenate strings for user's full name
full_name = first_name + " " + last_name

print(f"Welcome, {full_name}!")

#manipulate strings...preferrable have used lowercase when inputting to see the manipulation
print(first_name.upper())
print(first_name.title())
print(full_name.title())

#calculate age in months
age_in_months = age * 12
print(age_in_months)

#favourite number rounded off to 2 decimal places
rounded = round(fav_no, 2)
print(rounded)

print(type(first_name))
print(type(last_name))
print(type(age))
print(type(fav_no))
print(type(rounded))