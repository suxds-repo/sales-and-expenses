from PyQt5.QtWidgets import QMenuBar, QActionGroup
from PyQt5.QtCore import pyqtSlot, pyqtSignal


class MainMenu(QMenuBar):

    sales_mode_request = pyqtSignal()
    charges_mode_request = pyqtSignal()
    warehouses_mode_request = pyqtSignal()
    expense_items_mode_request = pyqtSignal()

    def __init__(self, parent=None):
        super().__init__(parent)

        sales_menu = self.addMenu('Edit')
        self.__sales_menu_action = sales_menu.menuAction()
        self.__sales_add = sales_menu.addAction('Add')
        self.__sales_update = sales_menu.addAction('Update')
        self.__sales_delete = sales_menu.addAction('Delete')

        charges_menu = self.addMenu('Edit')
        self.__charges_menu_action = charges_menu.menuAction()
        self.__charges_add = charges_menu.addAction('Add')
        self.__charges_update = charges_menu.addAction('Update')
        self.__charges_delete = charges_menu.addAction('Delete')

        warehouses_menu = self.addMenu('Edit')
        self.__warehouses_menu_action = warehouses_menu.menuAction()
        self.__warehouse_add = warehouses_menu.addAction('Add')
        self.__warehouse_update = warehouses_menu.addAction('Update')
        self.__warehouse_delete = warehouses_menu.addAction('Delete')

        expense_items_menu = self.addMenu('Edit')
        self.__expense_items_menu_action = expense_items_menu.menuAction()
        self.__expense_items_add = expense_items_menu.addAction('Add')
        self.__expense_items_update = expense_items_menu.addAction('Update')
        self.__expense_items_delete = expense_items_menu.addAction('Delete')

        mode_menu = menu = self.addMenu('Tables')
        mode_action_group = ag = QActionGroup(self)
        self.mode_menu_action = menu.menuAction()

        self.__sales_mode_action = act = mode_menu.addAction('Sales')
        act.setCheckable(True)
        act.toggled.connect(self.toggle_sales_mode)
        ag.addAction(act)

        self.__charges_mode_action = act = mode_menu.addAction('Charges')
        act.setCheckable(True)
        act.toggled.connect(self.toggle_charges_mode)
        ag.addAction(act)

        self.__warehouses_mode_action = act = mode_menu.addAction('Warehouses')
        act.setCheckable(True)
        act.toggled.connect(self.toggle_warehouses_mode)
        ag.addAction(act)

        self.__expense_items_mode_action = act = mode_menu.addAction('Expense_items')
        act.setCheckable(True)
        act.toggled.connect(self.toggle_expense_items_mode)
        ag.addAction(act)

        self.hide()
        report_menu = self.addMenu('Reports')
        self.report_menu_action = report_menu.menuAction()
        self.__report_income_this_month = report_menu.addAction('Report month income')
        self.__report_interval_income = report_menu.addAction('Report interval income')

        user_menu = self.addMenu('User')
        self.user_menu_action = user_menu.menuAction()
        self.__show_username = user_menu.addAction('Show username')

        export_menu = self.addMenu('Export')
        self.export_menu_action = export_menu.menuAction()
        self.__export_sales = export_menu.addAction('Export table sales')
        self.__export_charges = export_menu.addAction('Export table charges')
        self.__export_warehouses = export_menu.addAction('Export table warehouses')
        self.__export_expense_items = export_menu.addAction('Export table expense_items')

    def export_sales (self):
        return self.__export_sales

    def export_charges(self):
        return self.__export_charges

    def export_warehouses(self):
        return self.__export_warehouses

    def export_expense_items(self):
        return self.__export_expense_items

    def show_username(self):
        return self.__show_username

    def report_income_this_month(self):
        return self.__report_income_this_month

    def report_interval_income(self):
        return self.__report_interval_income

    def lock(self):
        self.mode_menu_action.setEnabled(False)
        self.report_menu_action.setEnabled(False)
        self.user_menu_action.setEnabled(False)
        self.export_menu_action.setEnabled(False)

    def hide(self):

        self.__sales_menu_action.setEnabled(False)
        self.__sales_menu_action.setVisible(False)
        self.__sales_add.setEnabled(False)
        self.__sales_update.setEnabled(False)
        self.__sales_delete.setEnabled(False)

        self.__charges_menu_action.setEnabled(False)
        self.__charges_menu_action.setVisible(False)
        self.__charges_add.setEnabled(False)
        self.__charges_update.setEnabled(False)
        self.__charges_delete.setEnabled(False)

        self.__warehouses_menu_action.setEnabled(False)
        self.__warehouses_menu_action.setVisible(False)
        self.__warehouse_add.setEnabled(False)
        self.__warehouse_update.setEnabled(False)
        self.__warehouse_delete.setEnabled(False)

        self.__expense_items_menu_action.setEnabled(False)
        self.__expense_items_menu_action.setVisible(False)
        self.__expense_items_add.setEnabled(False)
        self.__expense_items_update.setEnabled(False)
        self.__expense_items_delete.setEnabled(False)

    @pyqtSlot(bool)
    def toggle_sales_mode(self, enable):
        if not enable:
            self.__sales_menu_action.setEnabled(False)
            self.__sales_menu_action.setVisible(False)
            self.__sales_add.setEnabled(False)
            self.__sales_update.setEnabled(False)
            self.__sales_delete.setEnabled(False)
        else:
            self.sales_mode_request.emit()

    @pyqtSlot(bool)
    def toggle_charges_mode(self, enable):
        if not enable:
            self.__charges_menu_action.setEnabled(False)
            self.__charges_menu_action.setVisible(False)
            self.__charges_add.setEnabled(False)
            self.__charges_update.setEnabled(False)
            self.__charges_delete.setEnabled(False)
        else:
            self.charges_mode_request.emit()

    @pyqtSlot(bool)
    def toggle_warehouses_mode(self, enable):
        if not enable:
            self.__warehouses_menu_action.setEnabled(False)
            self.__warehouses_menu_action.setVisible(False)
            self.__warehouse_add.setEnabled(False)
            self.__warehouse_update.setEnabled(False)
            self.__warehouse_delete.setEnabled(False)
        else:
            self.warehouses_mode_request.emit()

    @pyqtSlot(bool)
    def toggle_expense_items_mode(self, enable):
        if not enable:
            self.__expense_items_menu_action.setEnabled(False)
            self.__expense_items_menu_action.setVisible(False)
            self.__expense_items_add.setEnabled(False)
            self.__expense_items_update.setEnabled(False)
            self.__expense_items_delete.setEnabled(False)
        else:
            self.expense_items_mode_request.emit()

    def set_mode_sales(self, widget):
        self.__sales_add.triggered.connect(widget.add)
        self.__sales_update.triggered.connect(widget.update)
        self.__sales_delete.triggered.connect(widget.delete)

        self.__sales_menu_action.setEnabled(True)
        self.__sales_menu_action.setVisible(True)
        self.__sales_add.setEnabled(True)
        self.__sales_update.setEnabled(True)
        self.__sales_delete.setEnabled(True)

    def set_mode_charges(self, widget):
        self.__charges_add.triggered.connect(widget.add)
        self.__charges_update.triggered.connect(widget.update)
        self.__charges_delete.triggered.connect(widget.delete)

        self.__charges_menu_action.setEnabled(True)
        self.__charges_menu_action.setVisible(True)
        self.__charges_add.setEnabled(True)
        self.__charges_update.setEnabled(True)
        self.__charges_delete.setEnabled(True)

    def set_mode_warehouses(self, widget):
        self.__warehouse_add.triggered.connect(widget.add)
        self.__warehouse_update.triggered.connect(widget.update)
        self.__warehouse_delete.triggered.connect(widget.delete)

        self.__warehouses_menu_action.setEnabled(True)
        self.__warehouses_menu_action.setVisible(True)
        self.__warehouse_add.setEnabled(True)
        self.__warehouse_update.setEnabled(True)
        self.__warehouse_delete.setEnabled(True)

    def set_mode_expense_items(self, widget):
        self.__expense_items_add.triggered.connect(widget.add)
        self.__expense_items_update.triggered.connect(widget.update)
        self.__expense_items_delete.triggered.connect(widget.delete)

        self.__expense_items_menu_action.setEnabled(True)
        self.__expense_items_menu_action.setVisible(True)
        self.__expense_items_add.setEnabled(True)
        self.__expense_items_update.setEnabled(True)
        self.__expense_items_delete.setEnabled(True)

