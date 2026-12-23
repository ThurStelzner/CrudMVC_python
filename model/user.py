from functions import conexao
import mysql.connector as mysql
from datetime import datetime
from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError, InvalidHashError
from functions.conexao import sessao

class User:

    def __init__(self, nome=None, email=None, senha=None, senhaConfirm=None, criado_em=None, id=None):
        self.nome = nome
        self.email = email
        self.senha = senha
        self.senhaConfirm = senhaConfirm
        self.criado_em = criado_em or datetime.now()
        self.id = id
        pass

    def create(self): # depois adicionar o conf senha
        conn = None
        try:
            conn = conexao.conectarBanco()
            cursor = conn.cursor()

            if self.nome == "":
                raise ValueError("Nome inválido.")

            if not "@" in self.email or not "." in self.email:
                raise ValueError("Email inválido.")

            if len(self.senha) <= 3:
                raise ValueError("A senha deve ser maior que 3 caracteres.")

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

    def login(self):
        conn = None
        try:
            conn = conexao.conectarBanco()
            cursor = conn.cursor(dictionary=True)

            sql = "SELECT * FROM usuario WHERE email=%s"

            cursor.execute(sql, [self.email])
            usuario = cursor.fetchone()

            if usuario is None:
                raise VerifyMismatchError("Email ou senha incorretos.")
            
            senhaBanco = usuario['senha']

            PasswordHasher().verify(senhaBanco, self.senha)

            sessao['id_usuario'] = usuario['id_usuario']
            sessao['nome'] = usuario['nome']
            sessao['email'] = usuario['email']
            sessao['criado_em'] = str(usuario['criado_em'])
        except (TypeError, VerifyMismatchError, InvalidHashError) as e:
            raise TypeError("Email ou senha incorretos.") from e
        finally:
            if conn is not None:
                cursor.close()
                conn.close()

    def checkType(self):
        conn = None
        try:
            conn = conexao.conectarBanco()
            cursor = conn.cursor(dictionary=True)

            sql = "SELECT tipo FROM usuario WHERE id_usuario = %s"

            cursor.execute(sql, [self.id])
            usuario = cursor.fetchone()

            if usuario['tipo'] == 'admin':
                return "admin"
            elif usuario['tipo'] == 'comum':
                return "comum"

        except Exception as e:
            raise Exception("Tipo de usuárioo não encontrado") from e
