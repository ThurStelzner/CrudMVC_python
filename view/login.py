from controller.userController import UserController
from functions.conexao import sessao

def login():
    while True:
        email = input("Digite seu email: ").strip().lower()
        senha = input("Digite sua senha: ").strip()

        ok, msg = UserController().login(
            email,
            senha,
        )

        if ok:
            print(f"[SUCESSO] {msg}")
            print(sessao)
            return
        else:
            print(f"[ERRO] {msg}")

if __name__ == "__main__":
    login()