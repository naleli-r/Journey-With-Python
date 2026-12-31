from PyQt5.QtCore import *
from time import *

# defines a thread which emits signals with values 0 to 99
class LoopThread(QThread):

    update_label_signal = pyqtSignal(str)       # create signal
    
    def __init__(self):
        QThread.__init__(self)
        
    def run(self):          # run executed when start() method called
        for i in range(100):
            sleep(0.15)    # wait a little before emitting next signal
            self.update_label_signal.emit(str(i))         # emit signal
