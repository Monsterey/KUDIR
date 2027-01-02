#импорт библиотеки для работы с БД FIREBIRD
import fdb  # или from firebird.driver import connect
import globals
from datetime import date, timedelta


#создание подключения и курсора
def db_connect():
    my_connection = fdb.connect(
        dsn='Z:/AutoDealer/Database/2026.fdb',  # или укажите host, database, port отдельно
        user='SYSDBA',
        password='masterkey',
        charset='UTF8')
    print('DB is connected')
    return my_connection


def db_disconnect(connection):
    connection.close()


def req_data_sold_out(cursor):
    pass


def req_doc_out_ID(cursor):
    """получаем DOCUMENT_OUT_ID,NUMBER(номер расходного документа),DOCUMENT_REGISTRY_ID"""
    cursor.execute('''SELECT DOCUMENT_OUT_ID,NUMBER,DOCUMENT_REGISTRY_ID
                        FROM DOCUMENT_OUT_HEADER 
                        WHERE DOCUMENT_OUT_HEADER.STATE = 4
                        AND DOCUMENT_OUT_HEADER.DOCUMENT_TYPE_ID =3
                            ''')
    doc_out_id = cursor.fetchall()
    return doc_out_id


def req_goods_out(cursor,doc_out_id):
    #получаем SHOP_NOMENCLATURE_ID,COST(цена продажи),GOODS_COUNT(количество),GOODS_IN_ID
    cursor.execute(f"""
                        SELECT SHOP_NOMENCLATURE_ID,COST,DISCOUNT_FIX,GOODS_COUNT,GOODS_IN_ID
                        FROM GOODS_OUT
                        WHERE GOODS_OUT.DOCUMENT_OUT_ID ={doc_out_id[0]}
                    """)
    goods_out = (cursor.fetchall())
    return goods_out


def req_doc_in_ID_cost_in(cursor,goods_out):
    cursor.execute(f"""
                SELECT DOCUMENT_IN_ID,COST1
                FROM GOODS_IN
                WHERE GOODS_IN_ID = {goods_out[4]}
                """)
    doc_in_id_cost_in = cursor.fetchall()
    return doc_in_id_cost_in