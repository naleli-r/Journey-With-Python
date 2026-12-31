class Course:

    def __init__(self, cc='unknown', d='unknown'):
        self.course_code = cc
        self.description = d

    def __str__(self):
        return self.course_code + ',' + self.description
