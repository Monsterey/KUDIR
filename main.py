from functions import db_connect,db_disconnect,req_data_sold_out,output_new_version
import globals

def main():
    """подключаемся к БД"""
    connection= db_connect()
    cursor= connection.cursor()

    """Получаем сведения о документах реализации"""
    sold_data=req_data_sold_out(cursor)
    output_new_version(sold_data)
    """Получаем сведения о приходах"""

    """Получаем сведения о расходах в том числе о возвратах товара"""

    """создаем таблицу  и размещаем в ней данные"""

    """выводим таблицу в файл"""

    """Отключаемся от БД"""
    db_disconnect(connection)

if __name__ == "__main__":
    main()