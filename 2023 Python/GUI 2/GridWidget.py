import sys
from PyQt5.QtWidgets import * 

class GridWidget(QWidget):
    
    def __init__(self, parent=None):
        QWidget.__init__(self, parent)
        self.setGeometry(250, 250, 200, 150)
        self.setWindowTitle('Grid Window')

        label = QLabel('Username:')
        edit = QLineEdit()
        ok = QPushButton("OK")
        cancel = QPushButton("Cancel")
        grid = QGridLayout()			# create grid layout
        grid.addWidget(label,0,0)		# add label in position 0,0
        grid.addWidget(edit,0,1)		# add edit in position 0,1
        grid.addWidget(ok,1,0)		# add ok in position 1,0
        grid.addWidget(cancel,1,1)		# add cancel in position 1,1
        self.setLayout(grid)			# set grid layout as widget’s layout

def main():
    app = QApplication(sys.argv)
    grid_widget = GridWidget()
    grid_widget.show()
    sys.exit(app.exec_())

main()
