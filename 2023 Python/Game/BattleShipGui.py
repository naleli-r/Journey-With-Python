import sys                                                                      #standard Python sys module has been imported
from PyQt5.QtWidgets import *                                                   #PyQt5 modules have been imported
from PyQt5.QtGui import *                                                       #QTGui module has been imported

class BattleShipGame(QWidget):
    def __init__(self, parent = None):
        QWidget.__init__(self,parent)            
        self.setWindowTitle("BattleShip Game")   
        self.setGeometry(100, 100, 450,400)
        
        self.server_label = QLabel("Server Name:")                              #the label 'Server Name' was added
        self.server_label.setFont(QFont("Courier", 8, QFont.Bold))              #add font and make the label bold
        
        self.server_text_field = QLineEdit()
        self.connect_button = QPushButton("Connect")                            #the button 'Connect" was added
        self.connect_button.setFont(QFont("Courier", 8, QFont.Bold))            #add font and make the button bold
        
        self.disconnect_button = QPushButton("Disconnect")                      #the button 'Disconnect" was added
        self.disconnect_button.setFont(QFont("Courier", 8, QFont.Bold))         #add font and make the button bold
        self.disconnect_button.setEnabled(False)
        
        self.quit_button = QPushButton("Quit")                                  #the button 'Quit" was added
        self.quit_button.setFont(QFont("Courier", 8, QFont.Bold))               #add font and make the button bold
        
        self.game_board_label = QLabel("Board")                                 #the lable 'Board' was added
        self.game_board_label.setFont(QFont("Courier", 8, QFont.Bold))          #add fontand make the label bold
        
        self.message_area_label = QLabel("Message Area")                        #the label 'Message Area" was added
        self.message_area_label.setFont(QFont("Courier", 8, QFont.Bold))        #add fontand make the label bold
        self.message_area = QTextEdit()
        self.message_area.setReadOnly(True)

        # Add components to layout
        layout = QVBoxLayout()
        layout.addWidget(self.server_label)
        layout.addWidget(self.server_text_field)
        layout.addWidget(self.connect_button)
        layout.addWidget(self.disconnect_button)
        layout.addWidget(self.quit_button)
        layout.addWidget(self.game_board_label)
        layout.addWidget(self.message_area_label)
        layout.addWidget(self.message_area)
        self.setLayout(layout)

        # Connect signals to slots
        self.connect_button.clicked.connect(self.connect)      #from connect_to_server
        self.disconnect_button.clicked.connect(self.disconnect)#same as above
        self.quit_button.clicked.connect(self.quit)  
        
   #connecting to server
    def connect(self):
        name = self.server_text_field.text()
        self.disconnect_button.setEnabled(True)
        self.connect_button.setEnabled(False)
        self.message_area.append("Connected to server: {}".format(name))
    
    #disconnecting from server
    def disconnect():
        self.connect_button.setEnabled(True)
        self.disconnect_button.setEnabled(False)
        self.message_area.append("Disconnected from server")   
    
    #quiting the game
    def quit(self):
        self.close
       
        
def main():                       
    app = QApplication(sys.argv)     
    game_widget = BattleShipGame()         
    game_widget.show()                                         #show window         
    sys.exit(app.exec_())                                      #execute the main app event loop         
main() 