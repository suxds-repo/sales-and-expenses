from PyQt5.QtSql import QSqlQueryModel
import psycopg2
from Application import config_dict

SELECT_ALL = '''
    select id, name
        from expense_items ;
'''


INSERT = '''
    insert into expense_items(name)
        values (%s) ;
'''

UPDATE = '''
    update expense_items set
        name = %s
    where id = %s ;    
'''

DELETE = '''
    delete from charges where expense_item_id = %s;
    delete from expense_items where id = %s ;
'''


class Model(QSqlQueryModel):

    def __init__(self, parent=None):
        super().__init__(parent)
        self.obnovit()

    def obnovit(self):
        self.setQuery(SELECT_ALL)

    def add(self, name):
        conn = psycopg2.connect(host=config_dict['Database']['host'],
                                port=int(config_dict['Database']['port']),
                                dbname=config_dict['Database']['databasename'],
                                user=config_dict['Database']['username'],
                                password=config_dict['Database']['password'])
        cursor = conn.cursor()
        data = (name,)
        cursor.execute(INSERT, data)
        conn.commit()
        conn.close()
        self.obnovit()

    def update(self, id_expense_item, name,):
        conn = psycopg2.connect(host=config_dict['Database']['host'],
                                port=int(config_dict['Database']['port']),
                                dbname=config_dict['Database']['databasename'],
                                user=config_dict['Database']['username'],
                                password=config_dict['Database']['password'])
        cursor = conn.cursor()
        data = (name, id_expense_item)
        cursor.execute(UPDATE, data)
        conn.commit()
        conn.close()
        self.obnovit()

    def delete(self, id_expense_item):
        conn = psycopg2.connect(host=config_dict['Database']['host'],
                                port=int(config_dict['Database']['port']),
                                dbname=config_dict['Database']['databasename'],
                                user=config_dict['Database']['username'],
                                password=config_dict['Database']['password'])
        cursor = conn.cursor()
        data = (id_expense_item, id_expense_item)
        cursor.execute(DELETE, data)
        conn.commit()
        conn.close()
        self.obnovit()
