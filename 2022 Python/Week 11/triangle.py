# triangle.py
import math

def triangle_area(a, b, c):
 s=(a+b+c)/2
 return math.sqrt(s*(s-a)*(s-b)*(s-c))

def main():
 side_a = int(input('Enter the length of the first side: '))
 side_b = int(input('Enter the length of the second side: '))
 side_c = int(input('Enter the length of the third side: '))
 if side_a+side_b<side_c or side_b+side_c<side_a \
 or side_a+side_c<side_b:
  print('Sorry, those numbers don\'t describe a triangle.')
 else:
  print('The area of the triangle with sides of length ', end='')
  print(side_a, 'and', side_b, 'and', side_c, 'is ', end='')
  result = triangle_area(side_a, side_b, side_c)
  print(str(result)+'.')

if __name__=='__main__':
 main()