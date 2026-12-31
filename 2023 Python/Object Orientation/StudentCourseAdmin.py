from Student import Student
from Course import Course

def main():
    name = input('Enter students name:')
    student_number = input('Enter student number:')
    a_student = Student(name, student_number)
    while True:
        course_code = input('Enter course code:')
        description = input('Enter course description:')
        if course_code == '': break
        else: 
            a_student.add_course(Course(course_code, description))
    print(a_student)
    
main()
