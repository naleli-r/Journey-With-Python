import sys
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QLabel, QLineEdit, QPushButton, QTextEdit

class BattleshipGame(QWidget):
    def __init__(self):
        super().__init__()
        self.init_ui()

    def init_ui(self):
        self.setWindowTitle("Battleship Game")
        self.setGeometry(100, 100, 400, 500)

        # Create components
        self.server_label = QLabel("Server Name:")
        self.server_text_field = QLineEdit()
        self.connect_button = QPushButton("Connect")
        self.disconnect_button = QPushButton("Disconnect")
        self.disconnect_button.setEnabled(False)
        self.quit_button = QPushButton("Quit")
        self.game_board_label = QLabel("Game Board")
        self.message_area_label = QLabel("Message Area")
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
        self.connect_button.clicked.connect(self.connect_to_server)
        self.disconnect_button.clicked.connect(self.disconnect_from_server)
        self.quit_button.clicked.connect(self.quit_game)

    def connect_to_server(self):
        server_name = self.server_text_field.text()
        # TODO: Add logic for connecting to server
        self.disconnect_button.setEnabled(True)
        self.connect_button.setEnabled(False)
        self.message_area.append("Connected to server: {}".format(server_name))

    def disconnect_from_server(self):
        # TODO: Add logic for disconnecting from server
        self.connect_button.setEnabled(True)
        self.disconnect_button.setEnabled(False)
        self.message_area.append("Disconnected from server")

    def quit_game(self):
        self.close()

if __name__ == '__main__':
    app = QApplication(sys.argv)
    game = BattleshipGame()
    game.show()
    sys.exit(app.exec_())
