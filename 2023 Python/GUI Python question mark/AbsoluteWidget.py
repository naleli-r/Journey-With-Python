import sys
from PyQt5.QtWidgets import * 

class AbsoluteWidget(QWidget):
    def __init__(self, parent=None):
        QWidget.__init__(self, parent)
        self.setGeometry(250, 250, 200, 150)    	# x,y,width,height based on screen
        self.setWindowTitle('Absolute Window')
        label = QLabel('Label:',self)	# create Label, self object is parent
        label.move(50, 50)			# x,y based on window
        edit = QLineEdit(self)	             # create LineEdit, self object is parent
        edit.setGeometry(100,50,50,20)	# x,y,width,height based on window
        
def main():
    app = QApplication(sys.argv)
    abs_widget = AbsoluteWidget()
    abs_widget.show()
    sys.exit(app.exec_())

main()
