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

    rdoi=req_doc_out_ID(cursor)
    for doi in rdoi:
        rgo=req_goods_out(cursor,doi)
        for go in rgo:
            rdiici=req_doc_in_ID_cost_in(cursor,go)
            rpiadi=req_prov_ID_and_date_in(cursor,rdiici)
            rci=req_client_ID(cursor,rpiadi)
            rp=req_payment(cursor,rdiici)
            rpn=req_payment_name(cursor,rp)
            rcn=req_client_name(cursor,rci)

            sold_out_data=(rgo[0][0],rdoi[1],rcn[0][0],rpiadi[1].strftime("%d.%m.%y"),rp[0][1].strftime("%d.%m.%y"),
                   rpn[0][0],int(rgo[3]),(rgo[1]-rgo[2])*rgo[3],rdiici[0][1])
            print(sold_out_data)
    return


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


def req_prov_ID_and_date_in(cursor,doc_in_id_cost_in):
    #получаем PROVIDER_ID,DATE_REGISTRATION(дата прихода)
    cursor.execute(f"""
                            SELECT PROVIDER_ID,DATE_REGISTRATION
                            FROM DOCUMENT_IN
                            WHERE DOCUMENT_IN_ID ={doc_in_id_cost_in[0][0]}    
                            """)
    prov_id = cursor.fetchall()
    if prov_id[0][0]==None:
        prov_id_list=list(prov_id[0])
        prov_id_list[0]=2
        prov_id[0]=tuple(prov_id_list)

    return prov_id


def req_client_ID(cursor,prov_id):
    #получаем id поставщика
    cursor.execute(f"""
                SELECT CLIENT_ID
                FROM PROVIDER
                WHERE PROVIDER_ID ={prov_id[0][0]}   
                """)
    client_id = cursor.fetchall()
    return client_id


def req_payment(cursor,doc_out_id):
    #получаем тип платежа (карта- 7 /наличные- 1)
    cursor.execute(f"""
                            SELECT DOCUMENT_REGISTRY_ID
                            FROM DOCUMENT_REGISTRY
                            WHERE DOCUMENT_REGISTRY_ID ={doc_out_id[2]}
                            """)
    pay_doc_out_id = cursor.fetchall()
    cursor.execute(f"""
                            SELECT PAYMENT_TYPE_ID,PAYMENT_DATE
                            FROM PAYMENT
                            WHERE DOCUMENT_REGISTRY_ID={pay_doc_out_id[0][0]}
                            """)
    payment = cursor.fetchall()
    return payment

def req_payment_name(cursor,payment):
    """"Получение названия типа платежа"""
    cursor.execute(f"""
                SELECT NAME
                FROM PAYMENT_TYPE
                WHERE PAYMENT_TYPE_ID={payment[0][0]}
                """)
    payment_name = cursor.fetchall()
    return payment_name

def req_client_name(cursor,client_id):
    """Получение имени клиента"""
    cursor.execute(f"""
                SELECT FULLNAME
                FROM CLIENT
                WHERE CLIENT_ID={client_id[0][0]}     
                """)
    client_name = cursor.fetchall()
    return

#вывод в консоль
def output_to_console(doc_out_id,client_name,date_in,payment,,payment_name,goods_out,doc_in_id_cost_in):
    print(f'{goods_out[0][0]} |   {doc_out_id[1]}|            {client_name[0][0]}   |  {date_in.strftime("%d.%m.%y")}'
          f'|   {payment[0][1].strftime("%d.%m.%y")}|       {payment_name[0][0]}        |     {int(goods_out[3])}    '
          f'|{(goods_out[1]-goods_out[2])*goods_out[3]}  |   {doc_in_id_cost_in[0][1]}')


def output_new_version(sold_data):
    print(f' {sold_data[0]}|  {sold_data[1]}|  {sold_data[2]}|  {sold_data[3]}|  {sold_data[4]}|  {sold_data[5]}'
           f'{sold_data[6]}|  {sold_data[7]}|  {sold_data[8]}|')