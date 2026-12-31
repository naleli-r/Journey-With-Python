# simple PyQt application
import sys 		   	# imports standard Python sys module
from PyQt5.QtWidgets import *   # imports PyQt5 modules

def main():
    app = QApplication(sys.argv)   	# creates necessary app object
					# sys.argv command line parameter list
    widget = QWidget() 	# QWidget base class for all PyQt GUIs
    widget.resize(300, 200)	# resize window
    widget.setWindowTitle('Simple Window')	  # set window title
    widget.show() 		# show window
    sys.exit(app.exec_()) 	# start executing main app event loop
					# and return value to exit the system
main()
