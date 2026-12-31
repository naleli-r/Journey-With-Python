#Making the computer speak
print("Hello World!")

#Storing data in a variable
name = "Kwakhanya"
print(name)

#Making the code interactive
name = input("Enter your name? ")
print(f"Greetings, {name}.") #remember this from Java actually...formatting strings
print("Greetings, " + name + ".") #same thing but used concatenation instead of formatting

age = 23
print(f"{name} is {age} years old.") #formatting strings...would typically have to type cast 
                                     #age str(age) when just normally printitng

#YT video
first = input("First: ")
second = input("Second: ")
Sum = float(first)+float(second)
print(f"Sum: {Sum}")
print("Sum " + str(Sum))
#augmented operators, +=
#comparative operators, <, >, <=, >=, ==, !=...prints boolean
#logical operators, and, or, not...prints boolean
price = 25
print(price > 10 and price < 30) #True if BOTH are true
print(price > 10 or price > 26) #True if ONE is true
print(price < 10 or price > 26) #False if BOTH are false
print(not price > 10) #False bcz statement is true. it's the inverse of the statement, so it returns false. if the statement was false, it would return true
