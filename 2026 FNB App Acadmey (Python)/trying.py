x, y ,z = 5, 10, 15
print(x)
print(y)
print(z)

x, y = y, x
print(y)

a, b, c = "first letter", 6, 5.69

print(type(a))
print(type(b))
print(type(c))

print(a)
print(b)
print(c)

a, b = b, c

print(a)

#division../
print(6/4) 

#integer division/floor division...//...how many times the number can go in
print(6//4) #goes in once
print(5//2) #goes in twice
print(13//4) #goes in thrice

#modulus...%...remainder
print(6%4) #leaves 2
print(5%2) #leaves 1
print(13%4) #leaves 1

print(33%7//2*3)
#working out
#33%7 = 5
#5//2 = 2
#2*3 = 6

print(2+5*2**3)
#working out
#2**3 = 8
#5*8 = 40
#2+40 = 42

number = 1.233
print(type(number))
int_number = int(number)
print(int_number)
print(type(int_number))

print(bool(0))
print(bool(1))

#absolute values
print(abs(-9))

#divmod...quotient and modulus
    #whole number after dividing and the remainder
    #//, %
print(divmod(14,3))
#14//3...4, 14%3...2
print(divmod(16,9))
#16//9...1, 16%9...7

print(round(2.36589721122, 4))

#power, **
pow4 = pow(2,4)
pow_m = 2**4
print(f"These two, {pow4}, {pow_m} should be the same")

age = int(input("Age please: "))
name = input("Name please: ")

if age >= 18: #don't need to use curly braces, already indented 
    print("legal")
else:
    print("too young")
    
if len(name) > 5:
     print("name too long")
elif len(name) == 5:
    print("just right")
    
else:
    print("name too short")
    