from Person import Person
from Employee import Employee

def main():
    p1 = Person('Linda',19)
    e1 = Employee()
    e1.name = 'John'	# name inherited from Person
    e1.age = 20		# age inherited from Person
    e1.employee_number = '0123'
    print(p1)
    p1.display()
    print(e1)
    e1.display()
    
main()
