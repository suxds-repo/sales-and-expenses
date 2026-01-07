from PyQt5.QtSql import QSqlQueryModel
import psycopg2
from Application import config_dict

SELECT_ALL = '''
    select id, name, amount, quantity
        from warehouses ;
'''


INSERT = '''
    insert into warehouses(name, quantity, amount)
        values (%s, %s, %s) ;
'''

SELECT_ONE = '''
    select name, quantity, amount
        from warehouses 
        where id = %s ;
'''

UPDATE = '''
    update warehouses set
        name = %s,
        quantity = %s,
        amount = %s
    where id = %s ;    
'''

DELETE = '''
    delete from sales where warehouses_id = %s;
    delete from warehouses where id = %s ;
'''


class Model(QSqlQueryModel):

    def __init__(self, parent=None):
        super().__init__(parent)
        self.obnovit()

    def obnovit(self):
        self.setQuery(SELECT_ALL)

    def add(self, name, quantity, amount):
        conn = psycopg2.connect(host=config_dict['Database']['host'],
                                port=int(config_dict['Database']['port']),
                                dbname=config_dict['Database']['databasename'],
                                user=config_dict['Database']['username'],
                                password=config_dict['Database']['password'])
        cursor = conn.cursor()
        data = (name, quantity, amount)
        cursor.execute(INSERT, data)
        conn.commit()
        conn.close()
        self.obnovit()

    def update(self, id_warehouse, name, quantity, amount):
        conn = psycopg2.connect(host=config_dict['Database']['host'],
                                port=int(config_dict['Database']['port']),
                                dbname=config_dict['Database']['databasename'],
                                user=config_dict['Database']['username'],
                                password=config_dict['Database']['password'])
        cursor = conn.cursor()
        data = (name, quantity, amount, id_warehouse)
        cursor.execute(UPDATE, data)
        conn.commit()
        conn.close()
        self.obnovit()

    def delete(self, id_warehouse):
        conn = psycopg2.connect(host=config_dict['Database']['host'],
                                port=int(config_dict['Database']['port']),
                                dbname=config_dict['Database']['databasename'],
                                user=config_dict['Database']['username'],
                                password=config_dict['Database']['password'])
        cursor = conn.cursor()
        data = (id_warehouse, id_warehouse)
        cursor.execute(DELETE, data)
        conn.commit()
        conn.close()
        self.obnovit()

