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

        quantity_lbl = QLabel('quantity', parent=self)
        self.__quantity_edt = QLineEdit(parent=self)

        amount_lbl = QLabel('amount', parent=self)
        self.__amount_edt = QLineEdit(parent=self)

        ok_btn = QPushButton('OK', parent=self)
        cancel_btn = QPushButton('Cancel', parent=self)

        lay = QVBoxLayout(self)

        lay_name = QVBoxLayout()
        lay_name.setSpacing(0)
        lay_name.addWidget(name_lbl)
        lay_name.addWidget(self.__name_edt)
        lay.addLayout(lay_name)

        lay_quantity = QVBoxLayout()
        lay_quantity.setSpacing(0)
        lay_quantity.addWidget(quantity_lbl)
        lay_quantity.addWidget(self.__quantity_edt)
        lay.addLayout(lay_quantity)

        lay_amount = QVBoxLayout()
        lay_amount.setSpacing(0)
        lay_amount.addWidget(amount_lbl)
        lay_amount.addWidget(self.__amount_edt)
        lay.addLayout(lay_amount)

        lay2 = QHBoxLayout()
        lay2.addStretch()
        lay2.addWidget(ok_btn)
        lay2.addWidget(cancel_btn)
        lay.addLayout(lay2)

        cancel_btn.clicked.connect(self.reject)
        ok_btn.clicked.connect(self.finish)

    @pyqtSlot()
    def finish(self):
        if self.name is None or self.amount is None or self.quantity is None:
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

    @property
    def quantity(self):
        result = self.__quantity_edt.text().strip()
        if result == '':
            return None
        else:
            return result

    @quantity.setter
    def quantity(self, value):
        self.__quantity_edt.setText(value)

    @property
    def amount(self):
        result = self.__amount_edt.text().strip()
        if result == '':
            return None
        else:
            return result

    @amount.setter
    def amount(self, value):
        self.__amount_edt.setText(value)
