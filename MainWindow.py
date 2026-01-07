import os.path

from PyQt5.QtWidgets import QMainWindow, QApplication, QMessageBox, QTableWidgetItem, QVBoxLayout, QTableWidget, QDialog, QLabel, QWidget, QHBoxLayout
from PyQt5.QtCore import pyqtSlot
from MainMenu import MainMenu
from Login import LoginPassword, ChangePassword, check_password
from Login import password_hash
import psycopg2

from DialogReport import DialogIncomeReport, DialogIntervalIncomeReport

from EditTables import EditSales, EditWarehouses, EditCharges, EditExpenseItems
from Application import config_dict

SELECT_LOGIN = '''
    select id, f_login, f_password_hash, f_enabled
        from appuser
        where f_login = %s ;
'''

UPDATE_PHASH = '''
    update appuser set
        f_password_hash = %s
        where id = %s ;
'''

class MainWindow(QMainWindow):

    def __init__(self, parent=None):
        super().__init__(parent)

        main_menu = MainMenu(parent=self)
        self.setMenuBar(main_menu)

        main_menu.sales_mode_request.connect(self.sales_mode_on)
        main_menu.charges_mode_request.connect(self.charges_mode_on)
        main_menu.warehouses_mode_request.connect(self.warehouses_mode_on)
        main_menu.expense_items_mode_request.connect(self.expense_items_mode_on)

        main_menu.report_income_this_month().triggered.connect(self.toggle_month_interval)
        main_menu.report_interval_income().triggered.connect(self.toggle_interval_income)

        flag, self.username = self.authorize()
        if not flag:
            main_menu.lock()

        main_menu.show_username().triggered.connect(self.toggle_show_username)

        main_menu.export_sales().triggered.connect(self.export_sales)
        main_menu.export_charges().triggered.connect(self.export_charges)
        main_menu.export_warehouses().triggered.connect(self.export_warehouses)
        main_menu.export_expense_items().triggered.connect(self.export_expense_items)

    @pyqtSlot()
    def export_sales(self):
        conn = psycopg2.connect(host=config_dict['Database']['host'],
                                port=int(config_dict['Database']['port']),
                                dbname=config_dict['Database']['databasename'],
                                user=config_dict['Database']['username'],
                                password=config_dict['Database']['password'])

        cursor = conn.cursor()
        cursor.execute('SELECT * FROM sales')
        rows = cursor.fetchall()
        cursor.close()

        file_path = 'output_sales.txt'

        with open(file_path, 'w') as file:
            for row in rows:
                file.write('\t'.join(map(str, row)) + '\n')

        if os.path.getsize(file_path) > 0:
            title = 'Export'
            text = 'Success'
            QMessageBox.about(self, title, text)


    @pyqtSlot()
    def export_charges(self):
        conn = psycopg2.connect(host=config_dict['Database']['host'],
                                port=int(config_dict['Database']['port']),
                                dbname=config_dict['Database']['databasename'],
                                user=config_dict['Database']['username'],
                                password=config_dict['Database']['password'])

        cursor = conn.cursor()
        cursor.execute('SELECT * FROM charges')
        rows = cursor.fetchall()
        cursor.close()

        file_path = 'output_charges.txt'

        with open(file_path, 'w') as file:
            for row in rows:
                file.write('\t'.join(map(str, row)) + '\n')

        if os.path.getsize(file_path) > 0:
            title = 'Export'
            text = 'Success'
            QMessageBox.about(self, title, text)


    @pyqtSlot()
    def export_warehouses(self):
        conn = psycopg2.connect(host=config_dict['Database']['host'],
                                port=int(config_dict['Database']['port']),
                                dbname=config_dict['Database']['databasename'],
                                user=config_dict['Database']['username'],
                                password=config_dict['Database']['password'])

        cursor = conn.cursor()
        cursor.execute('SELECT * FROM warehouses')
        rows = cursor.fetchall()
        cursor.close()

        file_path = 'output_warehouses.txt'

        with open(file_path, 'w') as file:
            for row in rows:
                file.write('\t'.join(map(str, row)) + '\n')

        if os.path.getsize(file_path) > 0:
            title = 'Export'
            text = 'Success'
            QMessageBox.about(self, title, text)

    @pyqtSlot()
    def export_expense_items(self):
        conn = psycopg2.connect(host=config_dict['Database']['host'],
                                port=int(config_dict['Database']['port']),
                                dbname=config_dict['Database']['databasename'],
                                user=config_dict['Database']['username'],
                                password=config_dict['Database']['password'])

        cursor = conn.cursor()
        cursor.execute('SELECT * FROM expense_items')
        rows = cursor.fetchall()
        cursor.close()

        file_path = 'output_expense_items.txt'

        with open(file_path, 'w') as file:
            for row in rows:
                file.write('\t'.join(map(str, row)) + '\n')

        if os.path.getsize(file_path) > 0:
            title = 'Export'
            text = 'Success'
            QMessageBox.about(self, title, text)

    @pyqtSlot()
    def toggle_show_username(self):
        title = 'User name'
        text = f'Username is {self.username}'
        QMessageBox.about(self, title, text)

    @pyqtSlot()
    def toggle_month_interval(self):
        dia = DialogIncomeReport(self)
        if not dia.exec():
            return False
        conn = psycopg2.connect(host=config_dict['Database']['host'],
                                port=int(config_dict['Database']['port']),
                                dbname=config_dict['Database']['databasename'],
                                user=config_dict['Database']['username'],
                                password=config_dict['Database']['password'])
        cursor = conn.cursor()
        data = [dia.month, dia.year]
        cursor.callproc('get_income_by_month_and_year', data)
        results = cursor.fetchone()
        conn.close()
        self.show_ans(results[0])

    @pyqtSlot()
    def toggle_interval_income(self):
        dia = DialogIntervalIncomeReport(self)
        if not dia.exec():
            return False
        conn = psycopg2.connect(host=config_dict['Database']['host'],
                                port=int(config_dict['Database']['port']),
                                dbname=config_dict['Database']['databasename'],
                                user=config_dict['Database']['username'],
                                password=config_dict['Database']['password'])
        cursor = conn.cursor()
        data = [dia.date1, dia.date2]
        cursor.callproc('get_interval_income', data)
        results = cursor.fetchall()
        conn.close()
        self.show_ans2(results)

    @pyqtSlot()
    def show_ans(self, value):
        title = 'Results'
        text = f'Answer {value=}'
        QMessageBox.about(self, title, text)

    @pyqtSlot()
    def show_ans2(self, results):
        title = 'Results'

        dialog = QDialog(self)
        dialog.setWindowTitle(title)

        table_widget = QTableWidget(dialog)
        table_widget.setColumnCount(2)
        table_widget.setHorizontalHeaderLabels(['Good Name', 'All Sales'])
        table_widget.setRowCount(len(results))

        for i, (good_name, all_sales) in enumerate(results):
            item_good_name = QTableWidgetItem(str(good_name))
            item_all_sales = QTableWidgetItem(str(all_sales))

            table_widget.setItem(i, 0, item_good_name)
            table_widget.setItem(i, 1, item_all_sales)

        layout = QVBoxLayout(dialog)
        layout.addWidget(table_widget)

        dialog.exec_()

    def authorize(self):
        dia = LoginPassword(self)
        username = ''
        if not dia.exec():
            return False, username
        conn = psycopg2.connect(host=config_dict['Database']['host'],
                                port=int(config_dict['Database']['port']),
                                dbname=config_dict['Database']['databasename'],
                                user=config_dict['Database']['username'],
                                password=config_dict['Database']['password'])
        cursor = conn.cursor()
        data = (dia.login,)
        cursor.execute(SELECT_LOGIN, data)
        data = cursor.fetchone()
        conn.close()
        if data is None:
            return False, username
        id_user = data[0]
        login = data[1]
        username = login
        pwd_hash = data[2]
        enabled = data[3]
        if not enabled:
            return False, username
        if pwd_hash is None:
            if dia.password is not None:
                return False, username
            dia2 = ChangePassword(parent=self)
            if not dia2.exec():
                return False, username
            data = (password_hash(dia2.password), id_user)
            conn = psycopg2.connect(host=config_dict['Database']['host'],
                                    port=int(config_dict['Database']['port']),
                                    dbname=config_dict['Database']['databasename'],
                                    user=config_dict['Database']['username'],
                                    password=config_dict['Database']['password'])
            cursor = conn.cursor()
            cursor.execute(UPDATE_PHASH, data)
            conn.commit()
            conn.close()
        else:
            if not check_password(dia.password, pwd_hash):
                return False, username
        QApplication.instance().set_authorized(login)
        return True, username

    @pyqtSlot()
    def sales_mode_on(self):
        old = self.centralWidget()
        v = EditSales.View(parent=self)
        self.setCentralWidget(v)
        self.menuBar().set_mode_sales(v)
        if old is not None:
            old.deleteLater()

    @pyqtSlot()
    def charges_mode_on(self):
        old = self.centralWidget()
        v = EditCharges.View(parent=self)
        self.setCentralWidget(v)
        self.menuBar().set_mode_charges(v)
        if old is not None:
            old.deleteLater()

    @pyqtSlot()
    def warehouses_mode_on(self):
        old = self.centralWidget()
        v = EditWarehouses.View(parent=self)
        self.setCentralWidget(v)
        self.menuBar().set_mode_warehouses(v)
        if old is not None:
            old.deleteLater()

    @pyqtSlot()
    def expense_items_mode_on(self):
        old = self.centralWidget()
        v = EditExpenseItems.View(parent=self)
        self.setCentralWidget(v)
        self.menuBar().set_mode_expense_items(v)
        if old is not None:
            old.deleteLater()
