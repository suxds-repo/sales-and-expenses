from PyQt5.QtSql import QSqlQueryModel
import psycopg2
from Application import config_dict

SELECT_ALL = '''
    select id, amount, charge_date, expense_item_id
        from charges ;
'''


INSERT = '''
    insert into charges(amount, charge_date, expense_item_id)
        values (%s, %s, %s) ;
'''

UPDATE = '''
    update charges set
        amount = %s,
        charge_date = %s,
        expense_item_id = %s
    where id = %s ;    
'''

DELETE = '''
    delete from charges where id = %s;
'''


class Model(QSqlQueryModel):

    def __init__(self, parent=None):
        super().__init__(parent)
        self.obnovit()

    def obnovit(self):
        self.setQuery(SELECT_ALL)

    def add(self, amount, charge_date, expense_item_id):
        conn = psycopg2.connect(host=config_dict['Database']['host'],
                                port=int(config_dict['Database']['port']),
                                dbname=config_dict['Database']['databasename'],
                                user=config_dict['Database']['username'],
                                password=config_dict['Database']['password'])
        cursor = conn.cursor()
        data = (amount, charge_date, expense_item_id)
        cursor.execute(INSERT, data)
        conn.commit()
        conn.close()
        self.obnovit()

    def update(self, id_charges, amount, charge_date, expense_item_id):
        conn = psycopg2.connect(host=config_dict['Database']['host'],
                                port=int(config_dict['Database']['port']),
                                dbname=config_dict['Database']['databasename'],
                                user=config_dict['Database']['username'],
                                password=config_dict['Database']['password'])
        cursor = conn.cursor()
        data = (amount, charge_date, expense_item_id, id_charges)
        cursor.execute(UPDATE, data)
        conn.commit()
        conn.close()
        self.obnovit()

    def delete(self, id_charges):
        conn = psycopg2.connect(host=config_dict['Database']['host'],
                                port=int(config_dict['Database']['port']),
                                dbname=config_dict['Database']['databasename'],
                                user=config_dict['Database']['username'],
                                password=config_dict['Database']['password'])
        cursor = conn.cursor()
        data = (id_charges, )
        cursor.execute(DELETE, data)
        conn.commit()
        conn.close()
        self.obnovit()

