from functions.conexao import sessao
from controller.userController import UserController
from view.produto import cadastro
from view.produto import update

def home():
    while True:
        if sessao['id_usuario'] == None:
            print("[ERRO] deve estar logado para acessar home.")
            break

        try:
            print("=====HOME=LOJA=PYTHON=====")
            tipo = UserController().checkType(sessao['id_usuario'])
            if tipo == "admin":
                print(f"Olá, {sessao['nome']} {tipo}")
                print("1. Cadastrar produto")
                print("2. Atualizar produto")

                r = input("Escolha um opção: ")

                match r:
                    case "1":
                        cadastro.cadastro()
                    case "2":
                        update.update()

            elif tipo == "comum":
                print(f"Olá, {sessao['nome']}")

                r = input("Escolha um opção: ")
            else:
                print("Tipo de usuário não encontrado")
                return
        except Exception as e:
            print(f"[ERRO] erro inesperado: {e}")
            

if __name__ == "__main__":
    home()