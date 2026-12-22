from functions import conexao
from datetime import datetime

class Produto:

    def __init__(self, nome=None, preco=None, descricao=None, criado_em=None, id_usuario=None, id_produto=None):
        self.nome = nome
        self.preco = preco
        self.descricao = descricao
        self.criado_em = criado_em
        self.id_usuario = id_usuario
        self.id_produto = id_produto
        pass

    def create(self):
        conn = None
        try:
            conn = conexao.conectar_banco()
            cursor = conn.cursor()

            if self.preco <= 0:
                raise ValueError("O preço deve ser maior do que zero.")

            sql = "INSERT INTO produto (id_usuario, nome, preco, descricao, criado_em) VALUES (%s, %s, %s, %s, %s)"

            valores = [self.id_usuario, self.nome, self.preco, self.descricao, datetime.now()]

            cursor.execute(sql, valores)
            conn.commit()
        except Exception as e:
            raise e

        finally:
            if conn is not None:
                cursor.close()
                conn.close()