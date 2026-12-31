#List: ordered collection of items, []
cart = ["Apples", "Eggs", "Milk"]
print(cart[0])

cart.append("Bread")
print(cart)

for item in cart:
    print(item) #prints items listed out
    print(f"{item} was bought") #my own

#Dictionaries {}
student = {
            "name":"Thabo", #lowkey should've had my shit layed out like this boy
            "age": 23,
            "course":"Intro To Python"
            }
print(student["name"])
print(student["age"])
print(f"{student["name"]} studies {student["course"]}.")

#YouTube
nums = [1, 2, 3, 4, 5]
for num in nums:
    if num == 3:
        print("Found!")
        break #ends the loop as I have found what I was looking for, breaks out loop
    print(num)

for num1 in nums:
    if num1 == 3:
        #print("Found!")
        continue #skips 3, goes to the next iteration
    print(num1)

for num2 in nums: #nested loops
    for letter in "abc": #for each no, it'll loop through every character in string and print out no. & character
        print(num2, letter) #then move on to next no. and do it all over again

for i in range(10): #going through loop a certain number of time
    print(i) #10 items

x = 0
while x < 10:
    if x == 5:
        break #breaks out loop when x is 5
    print(x)
    x += 1

while True: #creates infinite loop
     if x == 5:
            break #HAS to be here or the loop won't endd
     print(x)
     x += 1

i = 1
while i <= 10:
    print(i*"*")
    i += 1 #i incramented by 1

#same thing done with for and while
#trying to print each number on a separate line
numbers = [1, 2, 3, 4, 5]
for item_each in numbers:
    print(item_each)
print("-"*10)

z = 0
while z < len(numbers):
    print(numbers[z])
    z += 1
#while is a longer process