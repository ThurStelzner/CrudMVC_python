from functions import conexao
from datetime import datetime
from mysql.connector import IntegrityError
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

            if self.nome == "":
                raise ValueError("O produto precisa ter um nome.")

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

    def update(self):
        conn = None
        try:
            conn = conexao.conectar_banco()
            cursor = conn.cursor()

            cursor.execute("SELECT id_produto FROM produto WHERE id_produto = %s",
                            (self.id_produto,),
                            )
            if cursor.fetchone() is None:
                raise ValueError("Produto não encontrado.")

            if self.nome == "":
                raise ValueError("O produto precisa ter um nome.")

            if self.preco <= 0:
                raise ValueError("O preço deve ser maior do que zero.")

            sql = "UPDATE produto SET id_usuario = %s, nome = %s, preco = %s, descricao = %s WHERE id_produto = %s"

            valores = [self.id_usuario, self.nome, self.preco, self.descricao, self.id_produto]

            cursor.execute(sql, valores)
            conn.commit()
        except IntegrityError as e:
            raise IntegrityError("Erro ao atualizar produto.") from e
        finally:
            if conn is not None:
                cursor.close()
                conn.close()

    def readAll(self):
        conn = None
        try:
            conn = conexao.conectar_banco()
            cursor = conn.cursor(dictionary=True)

            sql = """
                SELECT p.*, u.nome AS nome_usuario 
                FROM produto AS p
                INNER JOIN usuario AS u
                ON u.id_usuario = p.id_usuario
            """

            cursor.execute(sql)
            produtos = cursor.fetchall()

            return produtos
        except Exception as e:
            raise Exception("Ocorreu um erro ao listar os produtos.") from e
        finally:
            if conn is not None:
                cursor.close()
                conn.close()

    def delete(self, conf):
        conn = None
        if conf == "EXCLUIR":
            try:
                conn = conexao.conectar_banco()
                cursor = conn.cursor()

                cursor.execute("SELECT id_produto FROM produto WHERE id_produto = %s",
                    (self.id_produto,),
                    )
                if cursor.fetchone() is None:
                    raise ValueError("Produto não encontrado.")

                conn = conexao.conectar_banco()
                cursor = conn.cursor()

                sql = "DELETE FROM produto WHERE id_produto = %s"

                cursor.execute(sql, [self.id_produto])
                conn.commit()

            except IntegrityError as e:
                raise IntegrityError("Não foi possível excluir produto.") from e
            finally:
                if conn is not None:
                    cursor.close()
                    conn.close()
        else:
            raise ValueError("Valor digitado não corresponde a confirmação.")