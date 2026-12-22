from functions.conexao import sessao
from controller.userController import UserController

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
            elif tipo == "comum":
                print(f"Olá, {sessao['nome']}")
            else:
                print("Tipo de usuário não encontrado")
                return
        except Exception as e:
            print(f"[ERRO] erro inesperado: {e}")
            

if __name__ == "__main__":
    home()