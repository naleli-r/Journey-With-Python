import sys
from PyQt5.QtWidgets import * 
from PyQt5.QtGui import *
from LoopThread import LoopThread

class ThreadWidget(QWidget): # defines a GUI with button when clicked updates a label with 0 to 99
    def __init__(self, parent=None):
        QWidget.__init__(self, parent)
        self.setGeometry(250, 250, 200, 50)
        self.setWindowTitle('Thread Window')
        self.label = QLabel()
        self.ok = QPushButton("OK")
        hbox = QHBoxLayout()
        hbox.addWidget(self.label)
        hbox.addWidget(self.ok)
        self.setLayout(hbox)

        self.loop_thread = LoopThread()      # create thread   
        self.loop_thread.update_label_signal.connect(self.loop_thread_slot) # connect signals to slots
        self.ok.clicked.connect(self.ok_clicked)
        
    def loop_thread_slot(self, txt):  # slot which handles signal from thread
        self.label.setText(txt)

    def ok_clicked(self):
        self.loop_thread.start() # thread started

def main():
    app = QApplication(sys.argv)
    thread_widget = ThreadWidget()		# create MyWidget object
    thread_widget.show()
    sys.exit(app.exec_())

main()
