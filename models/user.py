from functions import conexao
import mysql.connector as mysql
from datetime import datetime
from argon2 import PasswordHasher

class User:

    def __init__(self, nome, email, senha, senhaConfirm, criado_em=None, id=None):
        self.nome = nome
        self.email = email
        self.senha = senha
        self.senhaConfirm = senhaConfirm
        self.criado_em = criado_em or datetime.now()
        self.id = id

    def create(self): # depois adicionar o conf senha
        conn = None
        try:
            conn = conexao.conectar_banco()
            cursor = conn.cursor()

            if not "@" in self.email or not "." in self.email:
                raise ValueError("Email inválido.")

            if self.senhaConfirm != self.senha:
                raise ValueError("As senhas não coincidem.")

            hashSenha = PasswordHasher().hash(self.senha)

            sql = "INSERT INTO usuario (nome, email, senha, criado_em) VALUES (%s, %s, %s, %s)"

            valores = [self.nome, self.email, hashSenha, self.criado_em]

            cursor.execute(sql, valores)
            conn.commit()

        except mysql.IntegrityError as e:
            if e.errno == 1062:
                raise ValueError("Email já está sendo utilizado.") from e
            raise RuntimeError("Não foi possível cadastrar o usuário.") from e
        except RuntimeError as e:
            raise RuntimeError("Erro ao conectar ao banco de dados.") from e
        finally:
            if conn is not None:
                cursor.close()
                conn.close()
