
import mysql.connector
from mysql.connector import Error
import hashlib

def conectar_banco():
    try:
        conexao = mysql.connector.connect(
            host='localhost',
            database='administracao',  
            user='root',
           password='ifsp'  
        )
        return conexao
    except Error as e:
        print(f"Erro ao conectar: {e}")
        return None

def Verifica_login(login, senha):
    conexao = conectar_banco()
    if conexao is None:
        return False
    
    try:
        cursor = conexao.cursor(dictionary=True)
        senha_md5 = hashlib.md5(senha.encode()).hexdigest()
        
    
        query = "SELECT * FROM tb_administracao WHERE login = %s AND password = %s"
        cursor.execute(query, (login, senha_md5))
        
        usuario = cursor.fetchone()
        cursor.close()
        conexao.close()
        
        return usuario is not None
        
    except Error as e:
        print(f"Erro ao verificar login: {e}")
        return False
    