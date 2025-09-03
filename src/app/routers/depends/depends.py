
import mysql.connector

def get_db():
    conexao = mysql.connector.connect(
        host="localhost",
        user="backend_user",
        password="victor123",
        database="sistemabar"
    )
    cursor = conexao.cursor(dictionary=True)  # retorna dict
    try:
        yield (conexao, cursor)  # ✅ sempre use parênteses
    finally:
        cursor.close()
        conexao.close()
