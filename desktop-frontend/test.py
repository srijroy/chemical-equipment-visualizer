import sys
from PyQt5.QtWidgets import QApplication, QWidget

app = QApplication(sys.argv)

w = QWidget()
w.setWindowTitle("Test Window")
w.resize(400, 200)
w.show()

sys.exit(app.exec_())
