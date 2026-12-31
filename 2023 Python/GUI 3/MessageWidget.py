import sys
from PyQt5.QtWidgets import * 

class MessageWidget(QWidget):
    def __init__(self, parent=None):
        QWidget.__init__(self, parent)
        self.setWindowTitle('Message Window')

        self.message = QLabel()       # widgets created as
        self.ok = QPushButton("OK")   # object variables with self
        self.cancel = QPushButton("Cancel") 
        vbox = QVBoxLayout()
        vbox.addWidget(self.message)
        vbox.addWidget(self.ok)
        vbox.addWidget(self.cancel)
        self.setLayout(vbox)
        self.ok.clicked.connect(self.ok_clicked) # signal connected to slot
        self.cancel.clicked.connect(self.cancel_clicked) # signal connected to slot

    def ok_clicked(self):
        self.message.setText('ok clicked')  # object variable accessible

    def cancel_clicked(self):
        self.close()  # close window

def main():
    app = QApplication(sys.argv)
    message_widget = MessageWidget()		# create MyWidget object
    message_widget.show()
    sys.exit(app.exec_())

main()
