import sys
from PyQt5.QtWidgets import * 
from PyQt5.QtGui import *

class FunkyWidget(QWidget):

    def __init__(self, parent=None):
        QWidget.__init__(self, parent)
        self.setWindowTitle('Funky Window')
        
        label = QLabel("This is a label")
        label.setPalette(QPalette(QColor("blue")))
        label.setAutoFillBackground(True)
        edit = QLineEdit()
        combo = QComboBox()
        combo.addItem("one")
        combo.addItem("two")
        combo.addItem("three")
        check = QCheckBox()
        check.toggle()
        pixmap = QPixmap("picture.jpg")
        pic_label = QLabel()
        pic_label.setPixmap(pixmap)
        button = QPushButton("BTN")
        button.setFont(QFont('Arial',10,2))        
        
        vbox = QVBoxLayout()	    
        vbox.addWidget(label)
        vbox.addWidget(edit)
        vbox.addWidget(combo)
        vbox.addWidget(check)
        vbox.addWidget(pic_label)
        vbox.addWidget(button)
        self.setLayout(vbox)

def main():
    app = QApplication(sys.argv)
    widget = FunkyWidget()
    widget.show()
    sys.exit(app.exec_())
    
main()