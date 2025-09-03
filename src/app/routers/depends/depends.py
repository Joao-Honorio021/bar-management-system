import mysql.connector

def get_db():
    conexao = mysql.connector.connect(
        host="localhost",
        user="backend_user",
        password="victor123",
        database="sistemabar"
    )
    cursor = conexao.cursor(dictionary=True)  # retorna dict em vez de tupla
    try:
        yield conexao, cursor
    finally:
        cursor.close()
        conexao.close()
