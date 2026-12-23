from controller.userController import UserController
from view.home import home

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
            return home()
        else:
            print(f"[ERRO] {msg}")

if __name__ == "__main__":
    login()