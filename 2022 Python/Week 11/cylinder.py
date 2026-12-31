# Naleli Ramashamole
# Program about calculating the volume of a cylinder
# 18 August 2022

import math

def circle_area(diameter):
    #diameter = eval(input("Enter diameter:")) #allow the user to input the diameter the want the circle to have
    area = (1/4)*math.pi*(diameter**2) #calculate the area of said cirlce
    return area

def cylnder_volume(diameter, height):
    volume = circle_area(diameter)*height    #still figuring you out
    return volume

def main():
    diameter = eval(input("Enter diameter:"))
    height = eval(input("The height:")) 
    vol = round(cylnder_volume(diameter,height),2) #round the function to 2 decimal places then assign it to the variable vol (volume)
    print('The volume of the cylinder is: {:.2f}'.format(vol)) #akere vol has to have 2 decimals
    
    
        
if __name__=='__main__':
    main()

