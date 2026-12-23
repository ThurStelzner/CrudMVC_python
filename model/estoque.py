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
            conn = conexao.conectarBanco()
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
        finally:
            if conn is not None:
                cursor.close()
                conn.close()

    def update(self):
        conn = None
        try:
            conn = conexao.conectarBanco()
            cursor = conn.cursor()

            cursor.execute("SELECT id_estoque FROM estoque WHERE id_estoque = %s", 
                        (self.id_estoque,),)

            if cursor.fetchone() is None:
                raise ValueError("Produto não encontrado.")

            sql = "UPDATE estoque SET quantidade = %s WHERE id_estoque = %s"

            valores = [self.quantidade, self.id_estoque]

            cursor.execute(sql, valores)
            conn.commit()
        except Exception as e:
            raise Exception("Não foi possível atualizar produto em estoque.") from e
        finally:
            if conn is not None:
                cursor.close()
                conn.close()

    def delete(self, conf):
        conn = None
        if conf == "EXCLUIR":
            try:
                conn = conexao.conectarBanco()
                cursor = conn.cursor()

                cursor.execute("SELECT id_estoque FROM estoque WHERE id_estoque = %s", 
                            (self.id_estoque,),)

                if cursor.fetchone() is None:
                    raise ValueError("Produto não encontrado.")

                sql = "DELETE FROM estoque WHERE id_estoque = %s"

                cursor.execute(sql, [self.id_estoque])
                conn.commit()
                
            except Exception as e:
                    raise Exception("Não foi possível atualizar produto em estoque.") from e
            finally:
                if conn is not None:
                    cursor.close()
                    conn.close()
        else:
            raise ValueError("Valor digitado não corresponde a confirmação.")

    def readAll(self):
        conn = None
        try:
            conn = conexao.conectarBanco()
            cursor = conn.cursor(dictionary=True)

            sql = """
                SELECT e.*, p.nome, p.preco
                FROM estoque AS e
                INNER JOIN produto AS p
                ON e.id_produto = p.id_produto
            """

            cursor.execute(sql)
            estoque = cursor.fetchall()

            return estoque
        except Exception as e:
            raise Exception("Erro ao listar estoque.") from e
        finally:
            if conn is not None:
                cursor.close()
                conn.close()