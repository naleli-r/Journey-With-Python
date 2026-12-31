class Rectangle:
    
    def __init__(self, w=4, h=3, c='*'):
        self.width = w
        self.height = h
        self.character = c
        
    def __str__(self):
        return (str(self.width) + ',' + str(self.height) + ',' + self.character)
    
    def draw(self):
        for row in range(self.height):
            for col in range(self.width):
                print(self.character,end='')
            print()
            
    def calculate_characters(self):
        return self.width*self.height
