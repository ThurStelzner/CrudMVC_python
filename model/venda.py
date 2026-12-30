from functions import conexao
from datetime import datetime

class Venda:
    def __init__(self, total=None, criado_em=None, estado=None, id_usuario=None, id_venda=None, id_estoque=None, quantidade=None):
        self.total = total
        self.criado_em = criado_em
        self.id_usuario = id_usuario
        self.id_venda = id_venda
        self.estado = estado
        self.id_estoque = id_estoque
        self.quantidade = quantidade

    def _obterVendaAberta(self, cursor):
        cursor.execute("""
            SELECT id_venda
            FROM venda
            WHERE id_usuario = %s AND estado = 'Pendente'
            ORDER BY id_venda DESC
            LIMIT 1
        """, (self.id_usuario,))
        venda = cursor.fetchone()
        return venda['id_venda'] if venda is not None else None

    def verificar(self, id_estoque):
        conn = None
        try:
            conn = conexao.conectarBanco()
            cursor = conn.cursor(dictionary=True)

            sql = """
                SELECT e.*, p.nome
                FROM estoque AS e
                INNER JOIN produto AS p ON e.id_produto = p.id_produto
                WHERE e.id_estoque = %s
            """

            cursor.execute(sql, (id_estoque,))
            return cursor.fetchone()
        except Exception as e:
            raise e
        finally:
            if conn is not None:
                cursor.close()
                conn.close()

    def create(self):
        conn = None
        cursor = None
        try:
            conn = conexao.conectarBanco()
            cursor = conn.cursor(dictionary=True)

            venda_id = self._obterVendaAberta(cursor)
            if venda_id is not None:
                self.id_venda = venda_id
                self.estado = "Pendente"
                return venda_id

            sql = "INSERT INTO venda (id_usuario, criado_em, estado) VALUES (%s, %s, %s)"
            valores = [self.id_usuario, datetime.now(), "Pendente"]

            cursor.execute(sql, valores)
            conn.commit()
            self.id_venda = cursor.lastrowid
            self.estado = "Pendente"
            return self.id_venda
        except Exception:
            if conn is not None:
                conn.rollback()
            raise
        finally:
            if cursor is not None:
                cursor.close()
            if conn is not None:
                conn.close()

    def getEstado(self):
        conn = None
        cursor = None
        try:
            conn = conexao.conectarBanco()
            cursor = conn.cursor(dictionary=True)

            sql = """
                SELECT estado
                FROM venda
                WHERE id_usuario = %s
                ORDER BY id_venda DESC
                LIMIT 1
            """

            cursor.execute(sql, (self.id_usuario,))
            venda = cursor.fetchone()
            return venda['estado'] if venda is not None else None
        except Exception as e:
            raise e
        finally:
            if cursor is not None:
                cursor.close()
            if conn is not None:
                conn.close()

    def adicionarItem(self):
        conn = None
        cursor = None
        try:
            if self.quantidade is None or self.quantidade <= 0:
                raise ValueError("A quantidade deve ser maior do que zero.")

            conn = conexao.conectarBanco()
            cursor = conn.cursor(dictionary=True)

            venda_id = self._obterVendaAberta(cursor)
            if venda_id is None:
                sql = "INSERT INTO venda (id_usuario, criado_em, estado) VALUES (%s, %s, %s)"
                valores = [self.id_usuario, datetime.now(), "Pendente"]
                cursor.execute(sql, valores)
                venda_id = cursor.lastrowid
            self.id_venda = venda_id

            sql = """
                SELECT e.id_produto, e.quantidade AS estoque, p.preco, p.nome
                FROM estoque AS e
                INNER JOIN produto AS p ON p.id_produto = e.id_produto
                WHERE e.id_estoque = %s
            """
            cursor.execute(sql, (self.id_estoque,))
            produto = cursor.fetchone()

            if produto is None:
                raise ValueError("Produto não encontrado no estoque.")

            sql = """
                SELECT id, quantidade
                FROM item_venda
                WHERE id_venda = %s AND id_produto = %s
                LIMIT 1
            """
            cursor.execute(sql, (venda_id, produto['id_produto']))
            item = cursor.fetchone()
            quantidade_atual = item['quantidade'] if item is not None else 0

            if quantidade_atual + self.quantidade > produto['estoque']:
                disponivel = produto['estoque'] - quantidade_atual
                raise ValueError(f"Estoque insuficiente para {produto['nome']}. Disponível: {disponivel}.")

            nova_quantidade = quantidade_atual + self.quantidade

            if item is not None:
                sql = "UPDATE item_venda SET quantidade = %s, preco_unidade = %s WHERE id = %s"
                valores = [nova_quantidade, produto['preco'], item['id']]
            else:
                sql = """
                    INSERT INTO item_venda (id_venda, id_produto, quantidade, preco_unidade, criado_em)
                    VALUES (%s, %s, %s, %s, %s)
                """
                valores = [venda_id, produto['id_produto'], nova_quantidade, produto['preco'], datetime.now()]

            cursor.execute(sql, valores)

            sql = """
                UPDATE venda
                SET total = (
                    SELECT COALESCE(SUM(quantidade * preco_unidade), 0)
                    FROM item_venda
                    WHERE id_venda = %s
                )
                WHERE id_venda = %s
            """
            cursor.execute(sql, (venda_id, venda_id))
            conn.commit()
        except Exception:
            if conn is not None:
                conn.rollback()
            raise
        finally:
            if cursor is not None:
                cursor.close()
            if conn is not None:
                conn.close()

    def listarItens(self):
        conn = None
        cursor = None
        try:
            conn = conexao.conectarBanco()
            cursor = conn.cursor(dictionary=True)

            sql = """
                SELECT iv.id, iv.id_produto, iv.quantidade, iv.preco_unidade,
                (iv.quantidade * iv.preco_unidade) AS subtotal,
                p.nome, p.descricao
                FROM item_venda AS iv
                INNER JOIN produto AS p ON p.id_produto = iv.id_produto
                INNER JOIN venda AS v ON v.id_venda = iv.id_venda
                WHERE v.id_usuario = %s AND v.estado = 'Pendente'
                ORDER BY iv.id
            """

            cursor.execute(sql, (self.id_usuario,))
            return cursor.fetchall()
        except Exception as e:
            raise e
        finally:
            if cursor is not None:
                cursor.close()
            if conn is not None:
                conn.close()

    def finalizarCompra(self):
        conn = None
        cursor = None
        try:
            conn = conexao.conectarBanco()
            cursor = conn.cursor(dictionary=True)

            venda_id = self._obterVendaAberta(cursor)
            if venda_id is None:
                raise ValueError("Nenhuma venda pendente para finalizar.")

            sql = """
                SELECT iv.id_produto, iv.quantidade, p.nome, e.quantidade AS estoque
                FROM item_venda AS iv
                INNER JOIN produto AS p ON p.id_produto = iv.id_produto
                LEFT JOIN estoque AS e ON e.id_produto = iv.id_produto
                WHERE iv.id_venda = %s
            """
            cursor.execute(sql, (venda_id,))
            itens = cursor.fetchall()

            if not itens:
                raise ValueError("O carrinho está vazio.")

            for item in itens:
                if item['estoque'] is None:
                    raise ValueError(f"O produto {item['nome']} não está mais no estoque.")
                if item['estoque'] < item['quantidade']:
                    raise ValueError(f"Estoque insuficiente para {item['nome']}. Disponível: {item['estoque']}.")

            sql = """
                UPDATE estoque AS e
                INNER JOIN item_venda AS iv ON iv.id_produto = e.id_produto
                SET e.quantidade = e.quantidade - iv.quantidade
                WHERE iv.id_venda = %s
            """
            cursor.execute(sql, (venda_id,))

            sql = "UPDATE venda SET estado = 'Pago' WHERE id_venda = %s AND estado = 'Pendente'"
            cursor.execute(sql, (venda_id,))
            if cursor.rowcount == 0:
                raise ValueError("Não foi possível finalizar a venda.")

            conn.commit()
        except Exception:
            if conn is not None:
                conn.rollback()
            raise
        finally:
            if cursor is not None:
                cursor.close()
            if conn is not None:
                conn.close()

    def cancelamento(self):
        conn = None
        cursor = None
        try:
            conn = conexao.conectarBanco()
            cursor = conn.cursor()

            sql = """
                UPDATE venda
                SET estado = %s
                WHERE estado = %s AND id_usuario = %s
                ORDER BY id_venda DESC
                LIMIT 1
            """

            cursor.execute(sql, ("Cancelado", "Pendente", self.id_usuario))
            if cursor.rowcount == 0:
                raise ValueError("Nenhuma venda pendente para cancelar.")

            conn.commit()
            self.estado = "Cancelado"
        except Exception:
            if conn is not None:
                conn.rollback()
            raise
        finally:
            if cursor is not None:
                cursor.close()
            if conn is not None:
                conn.close()
