import sys
from PyQt5.QtWidgets import *                                                   #PyQt5 modules have been imported
from PyQt5.QtGui import *                                                       #QTGui module has been imported
from PyQt5 import QtCore
from PyQt5.QtCore import *
from GameClient import GameClient


class BattleShipGame(QMainWindow):
    def __init__(self, parent = None):
        QMainWindow.__init__(self,parent)
        self.setWindowTitle("Battleship Game")
        self.setGeometry(100, 100, 400, 400)     
        self.setPalette(QPalette(QColor("darkCyan")))
        self.setAutoFillBackground(True)
        
        
        
        
        self.game_client = GameClient()
        self.loop_thread = LoopThread(self.game_client)
        self.loop_thread.connection.connect(self.loop_thread_slot)        
                
        
        # Server name label and text field
        server_label = QLabel("Server Name: ")
        server_label.setFont(QFont("Courier", 8, QFont.Bold))
        server_label.setPalette(QPalette(QColor("lightGray")))
        server_label.setAutoFillBackground(True)                 
        self.server_text = QTextEdit()
        self.server_text.setFixedSize(200, 25)
        
        # Role label and text field
        role_label = QLabel("Role: ")
        role_label.setFont(QFont("Courier", 8, QFont.Bold))
        role_label.setPalette(QPalette(QColor("lightGray")))
        role_label.setAutoFillBackground(True)                         
        self.role_text = QTextEdit()
        self.role_text.setReadOnly(True)
        self.role_text.setFixedSize(200, 25)
        self.role_text.move(80, 60)        

        # Connect and Disconnect buttons
        self.connect_button = QPushButton("Connect")
        self.connect_button.setFont(QFont('Courier', 8, QFont.Bold))        
        self.connect_button.clicked.connect(self.connect_to_server)
        self.connect_button.setPalette(QPalette(QColor("lightGray")))
        self.connect_button.setAutoFillBackground(True)                
        
        self.disconnect_button = QPushButton("Disconnect")
        self.disconnect_button.setFont(QFont('Courier', 8, QFont.Bold))      
        self.disconnect_button.clicked.connect(self.disconnect_from_server)
        self.disconnect_button.setPalette(QPalette(QColor("lightGray")))
        self.disconnect_button.setAutoFillBackground(True)  
        
        # New game button
        self.new_game_button = QPushButton("New game")
        self.new_game_button.clicked.connect(self.close)        
        self.new_game_button.setFont(QFont('Courier', 8, QFont.Bold))        
        self.new_game_button.setPalette(QPalette(QColor("lightGray")))
        self.new_game_button.setAutoFillBackground(True)        
        
        
        
        # Quit button
        self.quit_button = QPushButton("Quit")
        self.quit_button.setFont(QFont('Courier', 8, QFont.Bold))        
        self.quit_button.clicked.connect(self.close)
        self.quit_button.setPalette(QPalette(QColor("lightGray")))
        self.quit_button.setAutoFillBackground(True)        
        

        # Create a "How to Play" button
        self.how_to_play_button = QPushButton("How to Play")
        self.how_to_play_button.setFont(QFont('Courier', 8, QFont.Bold))        
        self.how_to_play_button.clicked.connect(self.show_how_to_play_message) 
        self.how_to_play_button.setPalette(QPalette(QColor("lightGray")))
        self.how_to_play_button.setAutoFillBackground(True)           
        
        
        
        
        #Create "Move" line edit
        your_move_label = QLabel("Your Move: ")
        self.your_move_text = QLineEdit()
        self.your_move_text.setFixedSize(800, 25)
        your_move_label.setFont(QFont("Courier", 8, QFont.Bold))
        your_move_label.setPalette(QPalette(QColor("lightGray")))
        your_move_label.setAutoFillBackground(True)         
        
        
        
        
        #Create a "Send Move" button
        self.send_move_button = QPushButton("Send Move")
        self.send_move_button.setFont(QFont('Courier', 8, QFont.Bold))        
        self.send_move_button.clicked.connect(self.send_move)
        self.send_move_button.setPalette(QPalette(QColor("lightGray")))
        self.send_move_button.setAutoFillBackground(True)        
        
              
                 

        # Message area Layout
        message_label = QLabel("Messages:")
        self.message_area = QTextEdit()
        self.message_area.setReadOnly(True)
        message_label.setFont(QFont("Courier", 8, QFont.Bold))
        message_label.setPalette(QPalette(QColor("lightGray")))
        message_label.setAutoFillBackground(True)        
        

        # Game board
        self.board_size = 6
        self.board = [[0 for _ in range(self.board_size)] for _ in range(self.board_size)]
        self.board_labels = [[QLabel() for _ in range(self.board_size)] for _ in range(self.board_size)]
        for i in range(self.board_size):
            for j in range(self.board_size):
                self.board_labels[i][j].setFixedSize(50, 50)
                self.board_labels[i][j].setStyleSheet("background-color: grey")
                self.board_labels[i][j].setContentsMargins(0, 0, 0, 0)

        # Create main widget and layout
        main_widget = QWidget(self)
        main_layout = QVBoxLayout()
        main_widget.setLayout(main_layout)
        
             
        # Server name and connect/disconnect buttons layout
        server_layout = QHBoxLayout()
        server_layout.addWidget(server_label)
        server_layout.addWidget(self.server_text)
        server_layout.addWidget(self.connect_button)
        server_layout.addWidget(self.disconnect_button)
        
        # Role of player
        role_layout = QHBoxLayout()
        role_layout.addWidget(role_label)
        role_layout.addWidget(self.role_text)         
        
        

        # Game board layout
        board_widget = QWidget(self)
        board_layout = QGridLayout()
        board_widget.setLayout(board_layout)

        for i in range(self.board_size):
            for j in range(self.board_size):
                board_layout.addWidget(self.board_labels[i][j], i, j)
                
               
                                
        #Quit button layout
        quit_layout = QHBoxLayout()
        quit_layout.addStretch()
        quit_layout.addWidget(self.new_game_button)        
        quit_layout.addWidget(self.quit_button)
        
        
        # layout for your move
        yourmove_layout = QHBoxLayout()
        yourmove_layout.addWidget(your_move_label)
        yourmove_layout.addWidget(self.your_move_text)
                

        # Add all components to main layout
        main_layout.addLayout(server_layout)
        main_layout.addLayout(role_layout)        
        main_layout.addWidget(message_label)
        main_layout.addWidget(self.message_area)
        main_layout.addWidget(board_widget)
        main_layout.addLayout(quit_layout)
        main_layout.addLayout(yourmove_layout)
        main_layout.addWidget(self.send_move_button)
        main_layout.addWidget(self.how_to_play_button)
        
       

        # Set main widget as central widget
        self.setCentralWidget(main_widget)
        
        
        
        
  
    def show_how_to_play_message(self):
        message_box = QMessageBox()
        message_box.setWindowTitle("How to Play")
        message_box.setText("Welcome to the Battleship game!\n\nThe game is played on a 6x6 board, and each player has to enter the co-ordinates of where they want their to go on that board using the co-ordinates (0-5),(0,5). HAVE FUN!!  ")
        message_box.exec_()        
        
    def send_move(self):
        move = self.your_move_text.text()
        move = self.your_move_text.toPlainText()  # get the text from the "Your 
        self.your_move_text.clear()  # clear the text box        
    
        

    def connect_to_server(self):
        server_name = self.server_text.toPlainText()
        try:
            self.message_area.append(f"Connected to {server_name}...")
            self.loop_thread.start()
        except Exception as e:
            print("Error connecting to server", e)             
            

    def disconnect_from_server(self):
        server_name = self.server_text.toPlainText()
        self.message_area.append(f"Disconnected from server {server_name}...")
        
    def loop_thread_slot(self, message):
        print(message)         
        
        
class LoopThread(QThread):
    connection = pyqtSignal(str) 

    def __init__(self, client):
        QThread.__init__(self)
        self.client = client

    def run(self):
        while True:
            msg = self.client.receive_message()
            if len(msg):
                self.connection.emit(msg)
            else:
                break

def main():                       
    app = QApplication(sys.argv)
    game_widget = BattleShipGame()
    game_widget.show()
    sys.exit(app.exec_())
main()