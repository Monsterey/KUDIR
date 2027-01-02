from functions import db_connect,db_disconnect,req_data_sold_out
import globals

def main():
    """подключаемся к БД"""
    connection= db_connect()
    cursor= connection.cursor()

    """Получаем сведения о документах реализации"""
    req_data_sold_out(cursor)
    """Получаем сведения о приходах"""

    """Получаем сведения о расходах в том числе о возвратах товара"""

    """создаем таблицу  и размещаем в ней данные"""

    """выводим таблицу в файл"""

    """Отключаемся от БД"""
    db_disconnect(connection)

if __name__ == "__main__":
    main()