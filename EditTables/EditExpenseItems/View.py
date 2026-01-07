from PyQt5.QtWidgets import QTableView, QMessageBox
from PyQt5.QtCore import pyqtSlot
import psycopg2
from Application import config_dict

from .Dialog import Dialog
from .Model import Model

SELECT_ONE = '''
    select name
        from expense_items 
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
                self.model().add(dia.name)
        except Exception as e:
            print(f"An error occurred during the update: {e}")
            QMessageBox.critical(self, 'Error', f"An error occurred during the update: {e}")
    @pyqtSlot()
    def update(self):
        dia = Dialog(parent=self)
        row = self.currentIndex().row()
        id_expense_item = self.model().record(row).value(0)
        try:
            conn = psycopg2.connect(host=config_dict['Database']['host'],
                                    port=int(config_dict['Database']['port']),
                                    dbname=config_dict['Database']['databasename'],
                                    user=config_dict['Database']['username'],
                                    password=config_dict['Database']['password'])
            cursor = conn.cursor()
            data = (id_expense_item,)
            cursor.execute(SELECT_ONE, data)
            result = cursor.fetchone()
            dia.name = result[0]
            conn.close()
            if dia.exec():
                self.model().update(id_expense_item, dia.name)
        except Exception as e:
            print(f"An error occurred during the update: {e}")
            QMessageBox.critical(self, 'Error', f"An error occurred during the update: {e}")

    @pyqtSlot()
    def delete(self):
        row = self.currentIndex().row()
        try:
            id_expense_item = int(self.model().record(row).value(0))
            ans = QMessageBox.question(self, 'Edit', 'Are you sure?')
            if ans == QMessageBox.Yes:
                self.model().delete(id_expense_item)
        except Exception as e:
            print(f"An error occurred during the update: {e}")
            QMessageBox.critical(self, 'Error', f"An error occurred during the update: {e}")