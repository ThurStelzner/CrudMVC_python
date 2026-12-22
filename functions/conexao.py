import mysql.connector

def conectar_banco():
    try:
        return mysql.connector.connect(
            host="localhost",
            user="root",
            database="python_db",
            password="",
        )
    except mysql.connector.Error as e:
        raise RuntimeError("Não foi possível conectar ao banco.") from e

sessao = {
    'id_usuario' : None,
    'nome' : None,
    'email' : None,
    'criado_em' : None,
}