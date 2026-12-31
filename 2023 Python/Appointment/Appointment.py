# Naleli Ramashamole
# Question 3
# 28 February 2023

from datetime import datetime

class Appointment:
    
    def __init__(self, i = 'unknown', ii = 'unknown', t = 'unknown', m = 'unknown'):
        self.pat = i
        self.doc = ii
        self.time = t
        self.memo = m
    
    def __str__(self):
        return(str(self.pat) + ', ' + str(self.doc) + ', ' + self.time + ', ' + self.memo + '.')
    
    def pat_id(self):
        self.pat = input('ID number (Patient):')
    
    def doc_id(self):
        self.doc = input('ID number (Doctor):')
    
    def timestamp(self):
        t_me = datetime.now()
        self.time = t_me.strftime('%d/%m/%Y, %H:%M:%S')
        