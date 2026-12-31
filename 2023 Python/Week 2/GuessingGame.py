#Naleli Ramashamole
#Question 1
#7 March 2023

import sys                                                     #standard Python sys module has been imported
from PyQt5.QtWidgets import *                                  #PyQt5 modules have been imported
from PyQt5.QtGui import *                                      #QTGui module has been imported
from random import*              

class myWidget(QWidget):                   
    def __init__(self,parent=None):           
        QWidget.__init__(self,parent)            
        self.setWindowTitle('Guessing Game')   
        self.setGeometry(300, 300, 500,350)   
       
        # widget on the left (picture)
        self.mickey = QPixmap('mickey.gif')
        self.pic_label = QLabel()
        self.pic_label.setPixmap(self.mickey)
        
    
        #create guess grid 
        guess_widget=QWidget()
        guess_grid = QGridLayout(self)
        self.guess_heading=QLabel('Guesses')                   #the label 'Guesses' was added
        self.guess_heading.setFont(QFont('Arial',12))          #the label is in the font Arial and is 12 points in size
        guess_grid.addWidget(self.guess_heading, 0,0)   
        
        guess_grid.addWidget(QLabel('Guess 1'), 1,0)
        guess_grid.addWidget(QLabel('Guess 2'), 2,0)
        guess_grid.addWidget(QLabel('Guess 3'), 3,0)
        
        #user inputs
        self.guessed1=QLabel('')
        self.guessed2=QLabel('')
        self.guessed3=QLabel('')
        guess_grid.addWidget(self.guessed1, 1,1)
        guess_grid.addWidget(self.guessed2, 2,1)
        guess_grid.addWidget(self.guessed3, 3,1)
        
        #corresponding messages to the user inputs
        self.message1=QLabel('')
        self.message2=QLabel('')
        self.message3=QLabel('')
        guess_grid.addWidget(self.message1, 1,2)
        guess_grid.addWidget(self.message2, 2,2)
        guess_grid.addWidget(self.message3, 3,2)
        
        self.input_edit=QLineEdit('')
        guess_grid.addWidget(self.input_edit, 4,1)             #user inputs the number they are guessing
        self.guess_button = QPushButton('Guess')
        guess_grid.addWidget(self.guess_button, 4,2)
        guess_widget.setLayout(guess_grid)
        self.guess_button.clicked.connect(self.guess_button_clicked)
        
        #create interface grid
        interface_widget=QWidget()
        interface_grid = QGridLayout(self) 
        self.interface_heading=QLabel('Interface')             #the label 'Interface' was added
        self.interface_heading.setFont(QFont('Arial',12))      #the label is in the font Arial and is 12 points in size
        interface_grid.addWidget(self.interface_heading, 0,0)   
        interface_grid.addWidget(QLabel('Picture'), 1,0)
        interface_grid.addWidget(QLabel('Colour'), 2,0)
        self.close_button = QPushButton('Close')
        interface_grid.addWidget(self.close_button, 3,0)
        self.close_button.clicked.connect(self.close_button_clicked)
    
        
        self.picture_combo=QComboBox()
        self.color_combo=QComboBox()
        self.picture_combo.addItem('mickey')                   #'mickey' has been added to the combobox
        self.picture_combo.addItem('pluto')                    #'pluto' has been added to the combobox
        self.color_combo.addItem('red')                        #the color red has been added to the combobox
        self.color_combo.addItem('blue')                       #the color blue has been added to the combobox
        
        interface_grid.addWidget(self.picture_combo, 1,1)
        interface_grid.addWidget(self.color_combo, 2,1)
        self.new_game = QPushButton('New Game')
        interface_grid.addWidget(self.new_game, 3,1)
        self.new_game.clicked.connect(self.new_game_clicked)
        
        self.change_button = QPushButton('Change')
        interface_grid.addWidget(self.change_button, 2,2)
        self.change_button.clicked.connect(self.change_button_clicked)
        
        interface_widget.setLayout(interface_grid)
        
        
        
        #vertical layout to join the guess grid and interface grid into one widget
        vertical_widget=QWidget()
        vbox = QVBoxLayout(self)
        vbox.addWidget(guess_widget)
        vbox.addWidget(interface_widget)
        vertical_widget.setLayout(vbox)
        
        
       #horizontal layout to join the widget of the picture and the product of the vertical layout
        hbox = QHBoxLayout()
        hbox.addWidget(self.pic_label)
        hbox.addWidget(vertical_widget)
        self.setLayout(hbox)
       
       
       
    def close_button_clicked(self):                            #the button 'close' has been defined
        self.close()                                           #when close is clicked, the game will close
        
    def new_game_clicked(self):                                #the button 'new game' has been defined  
        #user inputs
        self.guessed1.setText('')                              #when 'new game' is clicked, the numbers that were previosuly guessed will go away
        self.guessed2.setText('')
        self.guessed3.setText('')
        
        #corresponding messages to the user inputs
        self.message1.setText('')                              #when 'new game' is clicked, the message that corresponed with the previosuly guessed number will go away
        self.message2.setText('') 
        self.message3.setText('')      
        
    def change_button_clicked(self):                           #the button 'change' has been defined
        color = self.color_combo.currentText()                 
        self.setPalette(QPalette(QColor(color)))
        self.setAutoFillBackground(True)        
        picture = self.picture_combo.currentText()              
        self.pic_label.setPixmap(QPixmap(picture+'.gif'))      #the picture on the game will change into one that is selected    
        
    def guess_button_clicked(self):                            #the button 'guess' has been defined
        ran = randint(1,10)                                    #the game will select a random number between 1 and 10
        guessed_num=int(self.input_edit.displayText())         #user guessing the random number 
        
        if ran == guessed_num:                                 #if the user guessed the random number correctly, 'Correct' will be displayed on the game
            #'Correct!'
            if self.guessed1.text()=='':
                self.guessed1.setText(str(guessed_num))
                self.message1.setText('Correct!')
            elif self.guessed2.text()=='':
                self.guessed2.setText(str(guessed_num))
                self.message2.setText('Correct!')                
            elif self.guessed3.text()=='':
                self.guessed3.setText(str(guessed_num))
                self.message3.setText('Correct!')                
        elif ran > guessed_num:                                #if the number guessed the is smaller than the random number, 'Too small' will be displayed on the game
            #'Too small'
            if self.guessed1.text()=='':
                self.guessed1.setText(str(guessed_num))
                self.message1.setText('Too small')
            elif self.guessed2.text()=='':
                self.guessed2.setText(str(guessed_num))
                self.message2.setText('Too small')                
            elif self.guessed3.text()=='':
                self.guessed3.setText(str(guessed_num))
                self.message3.setText('Too small')             
            
        elif ran < guessed_num:                                #if the number guessed the is higher than the random number, 'Too high' will be displayed on the game
            #'Too high'
            if self.guessed1.Text()=='':
                self.guessed1.setText(str(guessed_num))
                self.message1.setText('Too high')
            elif self.guessed2.Text()=='':
                self.guessed2.setText(str(guessed_num))
                self.message2.setText('Too high')                
            elif self.guessed3.Text()=='':
                self.guessed3.setText(str(guessed_num))
                self.message3.setText('Too high')               
        
def main():                       
    app=QApplication(sys.argv)     
    game_widget=myWidget()         
    game_widget.show()                                         #show window         
    sys.exit(app.exec_())                                      #execute the main app event loop         
main()  












