from PyQt5.QtWidgets import QTableView, QMessageBox
from PyQt5.QtCore import pyqtSlot
import psycopg2
from Application import config_dict

from .Model import Model
from .Dialog import Dialog

SELECT_ONE = '''
    select amount, charge_date, expense_item_id
        from charges 
        where id = %s ;
'''

class View(QTableView):

    def __init__(self, parent=None):
        super().__init__(parent)

        model = Model(parent=self)
        self.setModel(model)

        self.setSelectionBehavior(self.SelectRows)
        self.setSelectionMode(self.SingleSelection)
        self.setWordWrap(False)

        vh = self.verticalHeader()
        vh.setSectionResizeMode(vh.Fixed)

    @pyqtSlot()
    def add(self):
        try:
            dia = Dialog(parent=self)
            if dia.exec():
                self.model().add(dia.amount, dia.charge_date, dia.expense_item_id)
        except Exception as e:
            print(f"An error occurred during the update: {e}")
            QMessageBox.critical(self, 'Error', f"An error occurred during the update: {e}")

    @pyqtSlot()
    def update(self):
        # @FIXME при редактировании без выбора - ошибка
        dia = Dialog(parent=self)
        row = self.currentIndex().row()
        id_charges = self.model().record(row).value(0)
        try:
            conn = psycopg2.connect(host=config_dict['Database']['host'],
                                    port=int(config_dict['Database']['port']),
                                    dbname=config_dict['Database']['databasename'],
                                    user=config_dict['Database']['username'],
                                    password=config_dict['Database']['password'])
            cursor = conn.cursor()
            data = (id_charges,)
            cursor.execute(SELECT_ONE, data)
            result = cursor.fetchone()
            dia.amount = str(result[0])
            dia.charge_date = str(result[1])
            dia.expense_item_id = str(result[2])
            conn.close()
            if dia.exec():
                self.model().update(id_charges, dia.amount, dia.charge_date, dia.expense_item_id)
        except Exception as e:
            print(f"An error occurred during the update: {e}")
            QMessageBox.critical(self, 'Error', f"An error occurred during the update: {e}")

    @pyqtSlot()
    def delete(self):
        # @FIXME при удалении без выбора - удаляется первый
        row = self.currentIndex().row()
        id_charges = self.model().record(row).value(0)
        try:
            ans = QMessageBox.question(self, 'Edit', 'Are you sure?')
            if ans == QMessageBox.Yes:
                self.model().delete(id_charges)
        except Exception as e:
            print(f"An error occurred during the update: {e}")
            QMessageBox.critical(self, 'Error', f"An error occurred during the update: {e}")
