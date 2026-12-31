word = "Computer"
print(word[-3:])

num = [1, 2, 3, 4, 5]
for i in num:
    if i ==2:
        print("two")
    else:
        print(i)
#age = input("Age: ")
#print(age+5)

name = input("Name")
print(f"Hello {name}")

print("Python"[-2])

no = 3.2
print(int(no))

print("hello, {0}".format(name))

checl = 123.45

for x in num:
    if x < 3:
        continue
    print(x)
    break

print(name.title().strip())
print(name.strip().title())

language = "Python"
print(language[5])

phrase = "ya wena"
print(phrase.title())
print(phrase.capitalize()) #only first word

print(5//2)

print(0.1 + 0.2 == 0.3)

for y in range(5):
    if y == 3:
        break
    print(y)

t = 5
if t > 10:
    print("bigger than 10")
elif t>0:
    print("bigger than 0")
else:
    ("either")

print(5  in [1,2,3,4])

print(round(no))
print(round(int(no)))
#print(convert.int(no))
#print(int.round(no))

print(int(round(3.6978)))

print(None==False)

five = 5
ten = 10
print("x" if five > ten else "y")

print(float(5))