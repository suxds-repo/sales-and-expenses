from PyQt5.QtWidgets import QDialog
from PyQt5.QtWidgets import QLabel, QLineEdit, QPushButton
from PyQt5.QtWidgets import QVBoxLayout, QHBoxLayout
from PyQt5.QtCore import pyqtSlot


class DialogIncomeReport(QDialog):

    def __init__(self, parent=None):
        super().__init__(parent)

        self.setWindowTitle('Monthly income report')

        month_lbl = QLabel('Month', parent=self)
        self.__month_edt = QLineEdit(parent=self)

        year_lbl = QLabel('Year', parent=self)
        self.__year_edt = QLineEdit(parent=self)

        ok_btn = QPushButton('OK', parent=self)
        cancel_btn = QPushButton('Cancel', parent=self)

        lay = QVBoxLayout(self)

        lay_month = QVBoxLayout()
        lay_month.setSpacing(0)
        lay_month.addWidget(month_lbl)
        lay_month.addWidget(self.__month_edt)
        lay.addLayout(lay_month)

        lay_year = QVBoxLayout()
        lay_year.setSpacing(0)
        lay_year.addWidget(year_lbl)
        lay_year.addWidget(self.__year_edt)
        lay.addLayout(lay_year)

        lay2 = QHBoxLayout()
        lay2.addStretch()
        lay2.addWidget(ok_btn)
        lay2.addWidget(cancel_btn)
        lay.addLayout(lay2)

        cancel_btn.clicked.connect(self.reject)
        ok_btn.clicked.connect(self.finish)

    @pyqtSlot()
    def finish(self):
        if self.month is None or self.year is None:
            return
        self.accept()

    @property
    def month(self):
        result = self.__month_edt.text().strip()
        if result == '':
            return None
        else:
            return result

    @property
    def year(self):
        result = self.__year_edt.text().strip()
        if result == '':
            return None
        else:
            return result


class DialogIntervalIncomeReport(QDialog):

    def __init__(self, parent=None):
        super().__init__(parent)

        self.setWindowTitle('Interval income report')

        date1_lbl = QLabel('First date', parent=self)
        self.__date1_edt = QLineEdit(parent=self)

        date2_lbl = QLabel('Second date', parent=self)
        self.__date2_edt = QLineEdit(parent=self)

        ok_btn = QPushButton('OK', parent=self)
        cancel_btn = QPushButton('Cancel', parent=self)

        lay = QVBoxLayout(self)

        lay_date1 = QVBoxLayout()
        lay_date1.setSpacing(0)
        lay_date1.addWidget(date1_lbl)
        lay_date1.addWidget(self.__date1_edt)
        lay.addLayout(lay_date1)

        lay_date2 = QVBoxLayout()
        lay_date2.setSpacing(0)
        lay_date2.addWidget(date2_lbl)
        lay_date2.addWidget(self.__date2_edt)
        lay.addLayout(lay_date2)

        lay2 = QHBoxLayout()
        lay2.addStretch()
        lay2.addWidget(ok_btn)
        lay2.addWidget(cancel_btn)
        lay.addLayout(lay2)

        cancel_btn.clicked.connect(self.reject)
        ok_btn.clicked.connect(self.finish)

    @pyqtSlot()
    def finish(self):
        if self.date1 is None or self.date2 is None:
            return
        self.accept()

    @property
    def date1(self):
        result = self.__date1_edt.text().strip()
        if result == '':
            return None
        else:
            return result

    @property
    def date2(self):
        result = self.__date2_edt.text().strip()
        if result == '':
            return None
        else:
            return result

