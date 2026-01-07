from PyQt5.QtWidgets import QDialog
from PyQt5.QtWidgets import QLabel, QLineEdit, QPushButton
from PyQt5.QtWidgets import QVBoxLayout, QHBoxLayout
from PyQt5.QtCore import pyqtSlot


class Dialog(QDialog):

    def __init__(self, parent=None):
        super().__init__(parent)

        self.setWindowTitle('Edit')

        name_lbl = QLabel('name', parent=self)
        self.__name_edt = QLineEdit(parent=self)

        ok_btn = QPushButton('OK', parent=self)
        cancel_btn = QPushButton('Cancel', parent=self)

        lay = QVBoxLayout(self)

        lay_name = QVBoxLayout()
        lay_name.setSpacing(0)
        lay_name.addWidget(name_lbl)
        lay_name.addWidget(self.__name_edt)
        lay.addLayout(lay_name)

        lay2 = QHBoxLayout()
        lay2.addStretch()
        lay2.addWidget(ok_btn)
        lay2.addWidget(cancel_btn)
        lay.addLayout(lay2)

        cancel_btn.clicked.connect(self.reject)
        ok_btn.clicked.connect(self.finish)

    @pyqtSlot()
    def finish(self):
        if self.name is None:
            return
        self.accept()

    @property
    def name(self):
        result = self.__name_edt.text().strip()
        if result == '':
            return None
        else:
            return result

    @name.setter
    def name(self, value):
        self.__name_edt.setText(value)
