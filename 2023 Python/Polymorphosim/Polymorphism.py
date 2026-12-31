from Person import Person
from Employee import Employee

def main():
    a_list = [Person('Jane',21), Employee('Thabo',29,'0234'), Person('Joe',21), Employee('Mike',28,'0345')]
    
    for item in a_list:
        item.display() # proper display() is called for Person or Employee object

main()    