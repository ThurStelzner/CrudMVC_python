from functions import conexao
from datetime import datetime

class Estoque:
    def __init__(self, quantidade=None, criado_em=None, id_produto=None, id_estoque=None):
        self.quantidade = quantidade
        self.criado_em = criado_em
        self.id_produto = id_produto
        self.id_estoque = id_estoque
        pass

    def create(self):
        conn = None
        try:
            conn = conexao.conectar_banco()
            cursor = conn.cursor()

            cursor.execute("SELECT id_produto FROM produto WHERE id_produto = %s", 
                        (self.id_produto,),
                        )

            if cursor.fetchone() == None:
                raise ValueError("Produto não encontrado.")

            sql = "INSERT INTO estoque (id_produto, quantidade, criado_em) VALUES (%s, %s, %s)"

            valores = [self.id_produto, self.quantidade, datetime.now()]

            cursor.execute(sql, valores)
            conn.commit()
        except Exception as e:
            raise Exception("Erro ao inserir produto ao estoque.")

    def readAll(self):
        conn = None
        try:
            conn = conexao.conectar_banco()
            cursor = conn.cursor()

            sql = """
                SELECT e.*, p.nome 
                FROM estoque AS e
                INNER JOIN produto AS p
                ON e.id_produto = p.id_produto
            """

            cursor.execute(sql)
            estoque = cursor.fetchall()

            return estoque
        except Exception as e:
            raise Exception("Erro ao listar estoque.") from e