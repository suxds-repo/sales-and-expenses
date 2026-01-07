from PyQt5.QtSql import QSqlQueryModel
import psycopg2
from Application import config_dict

SELECT_ALL = '''
    select id, amount, quantity, sale_date, warehouses_id
        from sales ;
'''


INSERT = '''
    insert into sales(amount, quantity, sale_date, warehouses_id)
        values (%s, %s, %s, %s) ;
'''

SELECT_ONE = '''
    select amount, quantity, sale_date, warehouses_id
        from sales 
        where id = %s ;
'''

UPDATE = '''
    update sales set
        amount = %s,
        quantity = %s, 
        sale_date = %s, 
        warehouses_id = %s
    where id = %s ;    
'''

DELETE = '''
    delete from sales where id = %s;
'''


class Model(QSqlQueryModel):

    def __init__(self, parent=None):
        super().__init__(parent)
        self.obnovit()

    def obnovit(self):
        self.setQuery(SELECT_ALL)

    def add(self, amount, quantity, sale_date, warehouses_id):
        conn = psycopg2.connect(host=config_dict['Database']['host'],
                                port=int(config_dict['Database']['port']),
                                dbname=config_dict['Database']['databasename'],
                                user=config_dict['Database']['username'],
                                password=config_dict['Database']['password'])
        cursor = conn.cursor()
        data = (amount, quantity, sale_date, warehouses_id)
        cursor.execute(INSERT, data)
        conn.commit()
        conn.close()
        self.obnovit()

    def update(self, id_sales, amount, quantity, sale_date, warehouses_id):
        conn = psycopg2.connect(host=config_dict['Database']['host'],
                                port=int(config_dict['Database']['port']),
                                dbname=config_dict['Database']['databasename'],
                                user=config_dict['Database']['username'],
                                password=config_dict['Database']['password'])
        cursor = conn.cursor()
        data = (amount, quantity, sale_date, warehouses_id, id_sales)
        cursor.execute(UPDATE, data)
        conn.commit()
        conn.close()
        self.obnovit()

    def delete(self, id_sales):
        conn = psycopg2.connect(host=config_dict['Database']['host'],
                                port=int(config_dict['Database']['port']),
                                dbname=config_dict['Database']['databasename'],
                                user=config_dict['Database']['username'],
                                password=config_dict['Database']['password'])
        cursor = conn.cursor()
        data = (id_sales, )
        cursor.execute(DELETE, data)
        conn.commit()
        conn.close()
        self.obnovit()

