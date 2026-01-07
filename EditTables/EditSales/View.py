from PyQt5.QtWidgets import QTableView, QMessageBox
from PyQt5.QtCore import pyqtSlot
import psycopg2
from Application import config_dict

from .Model import Model
from .Dialog import Dialog

SELECT_ONE = '''
    select amount, quantity, sale_date, warehouses_id
        from sales 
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
                self.model().add(dia.amount, dia.quantity, dia.sale_date, dia.warehouses_id)
        except Exception as e:
            print(f"An error occurred during the update: {e}")
            QMessageBox.critical(self, 'Error', f"An error occurred during the update: {e}")

    @pyqtSlot()
    def update(self):
        dia = Dialog(parent=self)
        row = self.currentIndex().row()
        id_sales = self.model().record(row).value(0)
        try:
            conn = psycopg2.connect(host=config_dict['Database']['host'],
                                    port=int(config_dict['Database']['port']),
                                    dbname=config_dict['Database']['databasename'],
                                    user=config_dict['Database']['username'],
                                    password=config_dict['Database']['password'])
            cursor = conn.cursor()
            data = (id_sales,)
            cursor.execute(SELECT_ONE, data)
            result = cursor.fetchone()
            dia.amount = str(result[0])
            dia.quantity = str(result[1])
            dia.sale_date = str(result[2])
            dia.warehouses_id = str(result[3])
            conn.close()
            if dia.exec():
                self.model().update(id_sales, dia.amount, dia.quantity, dia.sale_date, dia.warehouses_id)
        except Exception as e:
            print(f"An error occurred during the update: {e}")
            QMessageBox.critical(self, 'Error', f"An error occurred during the update: {e}")

    @pyqtSlot()
    def delete(self):
        row = self.currentIndex().row()
        try:
            id_sales = int(self.model().record(row).value(0))
            ans = QMessageBox.question(self, 'Edit', 'Are you sure?')
            if ans == QMessageBox.Yes:
                self.model().delete(id_sales)
        except Exception as e:
            print(f"An error occurred during the update: {e}")
            QMessageBox.critical(self, 'Error', f"An error occurred during the update: {e}")

