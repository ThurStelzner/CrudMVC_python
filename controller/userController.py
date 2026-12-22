from models.user import User
from functions import conexao
from datetime import datetime

class UserController:
    def create(self, nome, email, senha, senhaConfirm):
        user = User(nome, email, senha, senhaConfirm, criado_em=datetime.now())

        try:
            user.create()
            return True, "Usuário cadastrado com sucesso!"  
        except ValueError as e:
            return False, str(e)
        except RuntimeError as e:
            return False, str(e)