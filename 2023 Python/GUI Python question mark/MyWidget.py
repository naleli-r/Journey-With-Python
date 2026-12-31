# create custom widget app
import sys
from PyQt5.QtWidgets import *   # imports PyQt5 modules

class MyWidget(QWidget):	# MyWidget inherits from QWidget
    def __init__(self, parent=None):  	# parent defines parent widget
        QWidget.__init__(self, parent)	# super class constructor
        self.setGeometry(250, 250, 200, 150)       	# x,y,width,height
        self.setWindowTitle('Widget Window')
                
def main():
    app = QApplication(sys.argv)
    my_widget = MyWidget()		# create MyWidget object
    my_widget.show()
    sys.exit(app.exec_())

main()
