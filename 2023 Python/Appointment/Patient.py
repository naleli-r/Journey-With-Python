# Naleli Ramashamole
# Question 1
# 24 February 2023

import math
from Person import Person

class Patient(Person):
    
    def __init__(self, n = 'unknown', a = 0, i = 'unknown', ad = 'unknown', v = 0, f = 0):
        Person.__init__(self, n, a)
        self.idno = i
        self.address = ad
        self.visits = v
        self.fees = f 
    
    def __str__(self):
        return(self.name + ', ' + str(self.age) + ', '  + self.idno + ', ' + self.address + ', ' + str(self.visits) + ', ' + str(self.fees) + '.')    
    
    def med_fees(self):
        self.fees = 200*self.visits  
        
    def id_number(self):
        self.idno = input('ID number (Patient):')
    