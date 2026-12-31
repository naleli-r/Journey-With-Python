import sys
from PyQt5.QtWidgets import * 

class BoxWidget(QWidget):
    def __init__(self, parent=None):
        QWidget.__init__(self, parent)
        self.setGeometry(250, 250, 300, 150)
        self.setWindowTitle('Box Window')

        ok = QPushButton("OK")		# create ok button
        cancel = QPushButton("Cancel")	# create cancel button
        hbox = QHBoxLayout()	        # create horizontal box layout
        hbox.addWidget(ok)		# add ok button to box layout
        #hbox.addStretch(5)	        # add stretch space to box layout
        hbox.addWidget(cancel)	       # add cancel button to box layout
        self.setLayout(hbox)	       # set box layout as widget’s layout
        
def main():
    app = QApplication(sys.argv)
    box_widget = BoxWidget()
    box_widget.show()
    sys.exit(app.exec_())
    
main()