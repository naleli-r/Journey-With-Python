class Student:
    
    def __init__(self, n='unknown', sn='unknown'):
        self.name = n
        self.student_number = sn
        self.courses = []	#empty list
    
    def __str__(self):
        s = self.name + ',' + self.student_number
        for c in self.courses:
            s += '-' + str(c)
        return s
    
    def add_course(self, c):
        self.courses.append(c)
