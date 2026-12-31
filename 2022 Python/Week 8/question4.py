#Naleli Ramashamole
#Program about drawing a turtle
#7 August 2022

def main():
    import turtle
    
    turtle.shape('turtle')
    turtle.mode('logo')
    turtle.title("Drawing of a Turtle.") #new
    
    turtle.penup()
    turtle.forward(100)
    turtle.pendown() 
   
    turtle.circle(40) #new
    turtle.tilt(180) #new
    
    turtle.penup()
    turtle.home()
    turtle.left(90)
    turtle.forward(20)
    turtle.right(90)
    turtle.forward(10)
    
    turtle.pendown()
    turtle.tilt(180)
    turtle.pencolor('green')
    turtle.circle(60)
    
    turtle.pencolor('black')
    turtle.right(90)
    turtle.forward(5)
    turtle.left(180)
    turtle.dot(30, 'black') #new
    turtle.right(90)
        
    turtle.penup()
    turtle.left(90)
    turtle.forward(91)
    turtle.right(90)
    turtle.forward(30)
    turtle.left(90)
    turtle.forward(30)
    turtle.right(20)
    turtle.pendown()
    turtle.dot(30, 'black')    
    
    turtle.penup()
    for i in range(2):
        turtle.left(90)
        turtle.forward(50)
    turtle.backward(30)
    turtle.dot(30, 'black')
    turtle.goto((-49.73,-44.61)) #new
    turtle.dot(30, 'black')
main()