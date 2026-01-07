from PyQt5.QtWidgets import QTableView, QMessageBox, QDialog
from PyQt5.QtWidgets import QLabel, QLineEdit, QPushButton
from PyQt5.QtWidgets import QVBoxLayout, QHBoxLayout
from PyQt5.QtCore import pyqtSlot


class Dialog(QDialog):

    def __init__(self, parent=None):
        super().__init__(parent)

        self.setWindowTitle('Edit')

        amount_lbl = QLabel('amount', parent=self)
        self.__amount_edt = QLineEdit(parent=self)

        quantity_lbl = QLabel('quantity', parent=self)
        self.__quantity_edt = QLineEdit(parent=self)

        sale_date_lbl = QLabel('sale_date', parent=self)
        self.__sale_date_edt = QLineEdit(parent=self)

        warehouses_id_lbl = QLabel('warehouses_id', parent=self)
        self.__warehouses_id_edt = QLineEdit(parent=self)

        ok_btn = QPushButton('OK', parent=self)
        cancel_btn = QPushButton('Cancel', parent=self)

        lay = QVBoxLayout(self)

        lay_amount = QVBoxLayout()
        lay_amount.setSpacing(0)
        lay_amount.addWidget(amount_lbl)
        lay_amount.addWidget(self.__amount_edt)
        lay.addLayout(lay_amount)

        lay_quantity = QVBoxLayout()
        lay_quantity.setSpacing(0)
        lay_quantity.addWidget(quantity_lbl)
        lay_quantity.addWidget(self.__quantity_edt)
        lay.addLayout(lay_quantity)

        lay_sale_date = QVBoxLayout()
        lay_sale_date.setSpacing(0)
        lay_sale_date.addWidget(sale_date_lbl)
        lay_sale_date.addWidget(self.__sale_date_edt)
        lay.addLayout(lay_sale_date)

        lay_warehouses_id = QVBoxLayout()
        lay_warehouses_id.setSpacing(0)
        lay_warehouses_id.addWidget(warehouses_id_lbl)
        lay_warehouses_id.addWidget(self.__warehouses_id_edt)
        lay.addLayout(lay_warehouses_id)

        lay2 = QHBoxLayout()
        lay2.addStretch()
        lay2.addWidget(ok_btn)
        lay2.addWidget(cancel_btn)
        lay.addLayout(lay2)

        cancel_btn.clicked.connect(self.reject)
        ok_btn.clicked.connect(self.finish)

    @pyqtSlot()
    def finish(self):
        if self.amount is None or self.quantity is None or self.sale_date is None or self.warehouses_id is None:
            return
        self.accept()

    @property
    def sale_date(self):
        result = self.__sale_date_edt.text().strip()
        if result == '':
            return None
        else:
            return result

    @sale_date.setter
    def sale_date(self, value):
        self.__sale_date_edt.setText(value)

    @property
    def warehouses_id(self):
        result = self.__warehouses_id_edt.text().strip()
        if result == '':
            return None
        else:
            return result

    @warehouses_id.setter
    def warehouses_id(self, value):
        self.__warehouses_id_edt.setText(value)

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


