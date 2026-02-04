# This Python file uses the following encoding: utf-8
import sys

from PySide6.QtWidgets import QApplication, QWidget

# Important:
# You need to run the following command to generate the ui_form.py file
#     pyside6-uic form.ui -o ui_form.py, or
#     pyside2-uic form.ui -o ui_form.py
from ui_form import Ui_anaPencere

class anaPencere(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.ui = Ui_anaPencere()
        self.ui.setupUi(self)
        from datetime import datetime

        self.ui.label_saatBilgisi.setText(datetime.now().strftime("%d %b %Y %H:%M:%S"))



if __name__ == "__main__":
    app = QApplication(sys.argv)
    widget = anaPencere()
    widget.show()
    sys.exit(app.exec())
