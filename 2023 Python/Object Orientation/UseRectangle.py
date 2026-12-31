from Rectangle import Rectangle

def main():
    my_rectangle = Rectangle()
    my_rectangle.draw()
    my_rectangle_chars = my_rectangle.calculate_characters()
    print(my_rectangle_chars)
    
    another_rectangle = Rectangle(6,7,'&')
    another_rectangle.draw()
    
main()
