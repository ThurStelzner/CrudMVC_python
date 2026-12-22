from controller.userController import UserController

def cadastro():
    while True:
        nome = input("Digite seu nome: ").strip()
        email = input("Digite seu email: ").strip().lower()
        senha = input("Digite sua senha: ").strip()
        senhaConfirm = input("Confirme sua senha: ").strip()

        ok, msg = UserController().create(
            nome,
            email,
            senha,
            senhaConfirm,
        )
        if ok:
            print(f"[SUCESSO] {msg}")
            return
        else:
            print(f"[ERRO] {msg}")
        
if __name__ == "__main__":
    cadastro()