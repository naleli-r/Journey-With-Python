import sys
from PyQt5.QtWidgets import * 

class PanelWidget(QWidget):

    def __init__(self, parent=None):
        QWidget.__init__(self, parent)
        self.setGeometry(250, 250, 200, 150)
        self.setWindowTitle('Panel Window')

        # create widgets
        username_label = QLabel('Username:')
        password_label = QLabel('Password:')
        username_edit = QLineEdit()
        password_edit = QLineEdit()
        ok = QPushButton("OK")
        cancel = QPushButton("Cancel")

        # create layout for username and password
        grid = QGridLayout()           
        grid.addWidget(username_label,0,0) 
        grid.addWidget(username_edit,0,1)   
        grid.addWidget(password_label,1,0)
        grid.addWidget(password_edit,1,1)
        grid_widget = QWidget()
        grid_widget.setLayout(grid)

        # create layout for buttons
        hbox = QHBoxLayout()      
        hbox.addWidget(ok)         
        hbox.addWidget(cancel)
        hbox_widget = QWidget()
        hbox_widget.setLayout(hbox)

        # put layouts together
        vbox = QVBoxLayout()         
        vbox.addWidget(grid_widget)
        vbox.addWidget(hbox_widget)
        self.setLayout(vbox)

def main():
    app = QApplication(sys.argv)
    panel_widget = PanelWidget()
    panel_widget.show()
    sys.exit(app.exec_())

main()
