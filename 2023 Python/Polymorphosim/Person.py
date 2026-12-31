class Person:			# class heading
    
    def __init__(self,n='unknown',a=0):	# constructor object method 
        self.name = n			# initialising object variable
        self.age = a				# initialising object variable

    def __str__(self):		# object method converting object to string
        return(self.name + ',' + str(self.age))

    def increment_age(self):		# object method which increments age
        self.age += 1

    def display(self):		# object method which displays data
        print('Name:',self.name)
        print('Age:',self.age)
