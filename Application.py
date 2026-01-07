import sys
from PyQt5.QtWidgets import QApplication
from PyQt5.QtSql import QSqlDatabase
import configparser


def read_ini_to_dict():
    file_path = 'config.ini'
    config = configparser.ConfigParser()
    config.read(file_path)

    data_dict = {}

    for section_name in config.sections():
        section_data = {}
        for key, value in config.items(section_name):
            section_data[key] = value
        data_dict[section_name] = section_data

    return data_dict

config_dict = read_ini_to_dict()


class Application(QApplication):

    def __init__(self, argv):
        super().__init__(argv)

        self.__login = None

        db = QSqlDatabase.addDatabase('QPSQL')
        db.setHostName(config_dict['Database']['host'])
        db.setDatabaseName(config_dict['Database']['databasename'])
        db.setPort(int(config_dict['Database']['port']))
        db.setUserName(config_dict['Database']['username'])
        db.setPassword(config_dict['Database']['password'])
        ok = db.open()
        if ok:
            print('Connected to database', file=sys.stderr)
        else:
            print('Connection FAILED', file=sys.stderr)

    @property
    def login(self):
        return self.__login

    def set_authorized(self, login):
        self.__login = login
