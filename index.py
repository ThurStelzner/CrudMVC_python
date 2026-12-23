from view.user import cadastro
from view.user import login

def index():
    while True:
        try:
            print("=====LOJA=VIRTUAL=PYTHON=====")
            print("1. Login")
            print("2. Cadastro")
            print("0. Sair")
            print("=" * 29)

            r = input("Digite qual opção deseja: ").strip()

            if r == "1":
                login.login()
            elif r == "2":
                cadastro.cadastro()
            elif r == "0":
                print("Saindo...")
                break
            else:
                print("[ERRO] Opção inválida.")
        except KeyboardInterrupt:
            print("\nSaindo...")
            break

if __name__ == "__main__":
    index()