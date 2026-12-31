num1 = input("Enter the first number: ")
num2 = input("Enter the second number: ")
print(int(num1)+int(num2))

#we know this will be a semantic error as the output isn't what we want
#we want a the sum, but what's returned is a string concatenation of the two numbers
#convert the inputs to integers or floats before adding them together

# Core Data Types
# str : String/Text "hello" "j8868&**"
# int : Integer/Whole numbers 5 -1 10
# float : Decimal Numbers 5.23 6.1 
# bool : True or False...sometimes 0 and 1 are used to represent these values

#Type Casting
#converting variable from one type to another

#Calculating the tip
bill = float(input("Enter the bill amount: "))
tip = 0.15

val_tip = bill * tip
total_cost = bill + val_tip

print(f"Here's the tip: {val_tip}.")
print(f"Here's the rounded tip: {round(val_tip, 2)}.")

print(f"Here's the total cost: {total_cost}.")
print(f"Here's the total cost rounded: {round(total_cost, 2)}.")