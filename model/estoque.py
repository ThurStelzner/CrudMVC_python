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

            cursor.execute("""
                SELECT p.*
                FROM produto AS p
                LEFT JOIN estoque AS e ON e.id_produto = p.id_produto
                WHERE p.id_produto = %s
                AND e.id_produto IS NULL
            """, (self.id_produto,))

            if cursor.fetchone() == None:
                raise ValueError("Produto não encontrado.")

            if self.quantidade <= 0:
                raise ValueError("Quantidade tem que ser maior do que 0.")

            sql = "INSERT INTO estoque (id_produto, quantidade, criado_em) VALUES (%s, %s, %s)"

            valores = [self.id_produto, self.quantidade, datetime.now()]

            cursor.execute(sql, valores)
            conn.commit()
        except Exception as e:
            raise Exception("Erro ao inserir produto ao estoque.") from e
        finally:
            if conn is not None:
                cursor.close()
                conn.close()

    def update(self):
        conn = None
        try:
            conn = conexao.conectarBanco()
            cursor = conn.cursor()

            cursor.execute("""
                        SELECT * 
                        FROM estoque
                        WHERE id_estoque = %s
                    """, (self.id_estoque,))

            if cursor.fetchone() is None:
                raise ValueError("Produto não encontrado.")

            if self.quantidade <= 0:
                raise ValueError("Quantidade tem que ser maior do que 0.")

            sql = "UPDATE estoque SET quantidade = %s WHERE id_estoque = %s"

            valores = [self.quantidade, self.id_estoque]

            cursor.execute(sql, valores)
            conn.commit()
        except Exception as e:
            raise e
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
                SELECT e.*, p.nome, p.preco, p.descricao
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

    def readProducts(self):
        conn = None
        try:
            conn = conexao.conectarBanco()
            cursor = conn.cursor(dictionary=True)

            sql = """
                SELECT p.*, u.nome AS nome_usuario
                FROM produto AS p
                INNER JOIN usuario AS u ON u.id_usuario = p.id_usuario
                LEFT JOIN estoque AS e ON e.id_produto = p.id_produto
                WHERE e.id_produto IS NULL
            """

            cursor.execute(sql)
            return cursor.fetchall()
        except Exception as e:
            raise Exception("Erro ao listar produtos.") from e
        finally:
            if conn is not None:
                cursor.close()
                conn.close()

    def buscar(self, item):
        conn = None
        try:
            conn = conexao.conectarBanco()
            cursor = conn.cursor(dictionary=True)

            sql = """
                SELECT e.*, p.nome, p.descricao, p.preco
                FROM estoque AS e
                INNER JOIN produto AS p ON e.id_produto = p.id_produto
                WHERE nome LIKE %s
            """

            cursor.execute(sql, (f"%{item}%",))
            produtos = cursor.fetchall()

            return produtos
        except Exception as e:
            raise e
        finally:
            if conn is not None:
                cursor.close()
                conn.close()