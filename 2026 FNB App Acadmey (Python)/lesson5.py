#Countdown using while loop
count = 4

while count > 0:
    print(count)
    count = count - 1 #-=
print("Blast Off!!!")

#Building a simple rep counter
for rep in range(1, 4): #excludes 4
    print(f"This is rep no.{rep}")

#A guessing game
secret_word = "python"

while True:
    guess = input("Enter the programming language we are using: ").lower()
    if guess == secret_word:
        print("You guessed the correct language.")
        break #used to escape loop
    else:
        print("Incorrect guess, try again!!!")

#you can write a condition or use a boolean
#using boolean instead of a condition as condition would evaluate to True/False
for_sale = True
if for_sale:
    print("Item is for sale")
else:
    print("Item is not for sale")

online = False
if online:
    print("User is online")
else:
    print("User is offline")
print("="*60)

#logical operators and events
temp = 25
is_raining = False #not raining
#or
if temp > 35 or temp < 0 or is_raining: #if one of them is true...too hot, to cold, raining
    print("The outdoor event is cancelled")
else:
    print("The outdoor event is still scheduled")
print("="*60)

temp1 = 25
is_sunny = True
#and
if temp1 >= 28 and is_sunny: #both conditions have to be true, they aren't
    print("It's HOT outside")
    print("It is Sunny")
elif temp1 <= 0 and is_sunny:
    print("It's COLD outside")
    print("It is Sunny")
elif temp1 < 28 and temp1 > 0 and is_sunny: #0<temp1<28
    print("It's WARM outside")
    print("It is Sunny")
else:
    print("welp")
print("="*60)

temp2 = 20
is_sunny1 = False #it's not sunny
#not
if temp1 >= 28 and is_sunny1: #both conditions have to be true, they aren't
    print("It's HOT outside")
    print("It is Cloudy")
elif temp1 <= 0 and is_sunny1:
    print("It's COLD outside")
    print("It is Cloudy")
elif temp1 < 28 and temp1 > 0 and not is_sunny1: #not is_sunny evaluates to True, meaning it is sunny
    print("It's WARM outside")
    print("It is Cloudy")
else:
    print("welp")
print("="*60)

#while loops
name = input("Enter your name: ")

while name == "": #while this condition is true, continue to prompt the user to type in their name
    print("You did not enter your name.") #we can't continue unless they tyoe in their name
    name = input("Enter your name: ") #w/o it, code would run forever.
print(f"Hello {name.title()}.")
print("")

age = int(input("Enter your age: "))

while age < 0:
    print("Age is invalid")
    age = int(input("Enter your age: "))
print(f"{name.title()} is {age} years old")
print("")

food = input("Enter a food you like (q to quit): ")

while not food == "q": #want to escape when they press q, if not, we'll remain in loop
    print(f"You like {food}")
    food = input("Enter another food you like (q to quit): ")
print("Bye")
print("")

num = int(input("Enter a # between 1 - 10: "))

while num < 1 or num > 10:
    print(f"{num} is invalid")
    num = int(input("Enter a # between 1 - 10: "))
print(f"Your number is {num}")
print("="*60)

for x in reversed(range(1, 11, 2)): #11 is excluded
    print(x)    #can add the step you want it to count in range(1, 11, 2) -> 1, 3, 5, 7, 9
print("Happy New Year!")
print("")

credit_card = "1234-5678-9012-3456"

for x in credit_card:
    print(x) #prints alles in string individually and lists
print("")

for x in range(1, 21): #excluding 21
    if x == 13:
        continue #skip over 13
    else:
        print(x)
print("")

for x in range(1, 21): #excluding 21
    if x == 13:
        break #breaks out of loop and stops before 13
    else:
        print(x)
print("="*60)

user = "Admin"
logged_in = False

if user == "Admin" and logged_in: #evaluates if logged_in is True, it isn't
    print("Please log in")
else:
    print("Welcome")

if not logged_in: #not False is True, so evaluated
    print("Please log in")
else:
    print("Welcome")
print("="*60)

a = [1, 2, 3]
b = [1, 2, 3]

print(a==b) #evaluates to True because these lists are equal
print(a is b) #evaluates to False, because these are two different objects in memory and can print out locations
print(id(a)) #they are different. is checks if id is the same, and it's not
print(id(b)) #would be the same if = was used, assign