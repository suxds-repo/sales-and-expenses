from PyQt5.QtWidgets import QDialog
from PyQt5.QtWidgets import QLabel, QLineEdit, QPushButton
from PyQt5.QtWidgets import QVBoxLayout, QHBoxLayout
from PyQt5.QtCore import pyqtSlot


class Dialog(QDialog):

    def __init__(self, parent=None):
        super().__init__(parent)

        self.setWindowTitle('Edit')

        amount_lbl = QLabel('amount', parent=self)
        self.__amount_edt = QLineEdit(parent=self)

        charge_date_lbl = QLabel('charge_date', parent=self)
        self.__charge_date_edt = QLineEdit(parent=self)

        expense_item_id_lbl = QLabel('expense_item_id', parent=self)
        self.__expense_item_id_edt = QLineEdit(parent=self)

        ok_btn = QPushButton('OK', parent=self)
        cancel_btn = QPushButton('Cancel', parent=self)

        lay = QVBoxLayout(self)

        lay_amount = QVBoxLayout()
        lay_amount.setSpacing(0)
        lay_amount.addWidget(amount_lbl)
        lay_amount.addWidget(self.__amount_edt)
        lay.addLayout(lay_amount)

        lay_charge_date = QVBoxLayout()
        lay_charge_date.setSpacing(0)
        lay_charge_date.addWidget(charge_date_lbl)
        lay_charge_date.addWidget(self.__charge_date_edt)
        lay.addLayout(lay_charge_date)

        lay_expense_item_id = QVBoxLayout()
        lay_expense_item_id.setSpacing(0)
        lay_expense_item_id.addWidget(expense_item_id_lbl)
        lay_expense_item_id.addWidget(self.__expense_item_id_edt)
        lay.addLayout(lay_expense_item_id)

        lay2 = QHBoxLayout()
        lay2.addStretch()
        lay2.addWidget(ok_btn)
        lay2.addWidget(cancel_btn)
        lay.addLayout(lay2)

        cancel_btn.clicked.connect(self.reject)
        ok_btn.clicked.connect(self.finish)

    @pyqtSlot()
    def finish(self):
        if self.amount is None or self.charge_date is None or self.expense_item_id is None:
            return
        self.accept()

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

    @property
    def charge_date(self):
        result = self.__charge_date_edt.text().strip()
        if result == '':
            return None
        else:
            return result

    @charge_date.setter
    def charge_date(self, value):
        self.__charge_date_edt.setText(value)

    @property
    def expense_item_id(self):
        result = self.__expense_item_id_edt.text().strip()
        if result == '':
            return None
        else:
            return result

    @expense_item_id.setter
    def expense_item_id(self, value):
        self.__expense_item_id_edt.setText(value)
