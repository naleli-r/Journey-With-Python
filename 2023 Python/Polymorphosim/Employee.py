from Person import Person

class Employee(Person):   # Employee inherits from Person

    def __init__(self,n=None,a=None,en=None):
        Person.__init__(self,n,a) 	# calling Person constructor
        self.employee_number = en

    def __str__(self):
        return(self.name + ',' + str(self.age) + ',' + self.employee_number)

    def display(self):	    # display method overrided
        Person.display(self)
        print('Employee number:',self.employee_number)
