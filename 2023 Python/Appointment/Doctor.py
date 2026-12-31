# Naleli Ramashamole
# Question 2
# 28 February 2023

from Person import Person

class Doctor(Person):
     
     def __init__(self, n = 'unknown', a = 0, ii = 'unknown', add = 'unknown'):
          Person.__init__(self, n, a)
          self.idno = ii
          self.address = add
          
     def __str__ (self):
          return(self.name + ', ' + str(self.age) + ', ' + str(self.idno) + ', ' + self.address + '.')
     
     def id_number(self):
          self.idno = input('ID number (Doctor):')