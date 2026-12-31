from Person import Person 	# import Person class 
				# from Person module
def main():
    p = Person()		# creating object with constructor
    q = Person('John')	# creating object with constructor
    r = Person('Thandi',19) # creating object with constructor
    p.name = 'Linda'	# setting name for p
    p.age = 20		# setting age for p
    r.increment_age()	# calling increment_age() for r
    print(p)
    print(q)
    print(r)

main()