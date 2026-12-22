from models.user import User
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

    def login(self, email, senha):
        user = User(email=email, senha=senha)

        try:
            user.login()
            return True, "Login realizado com sucesso!"
        except (TypeError, RuntimeError) as e:
            return False, str(e)

    def checkType(self, id):
        user = User(id=id)

        try:
            user.checkType()
            if user.checkType() == "admin":
                return "admin"
            elif user.checkType() == "comum":
                return "comum"
            else:
                return "None"
        except Exception as e:
            return str(e)