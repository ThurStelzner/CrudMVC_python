from view.user import cadastro
from view.user import login
from controller.vendaController import VendaController
from functions.conexao import sessao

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
            ok, estado = VendaController().getEstado(sessao['id_usuario'])

            if not ok:
                print(f"\n[ERRO] {estado}")
                break

            if estado == "Pendente":
                print("[ALERTA] Você ainda não finalizou a compra do seu carrinho, \nquando fechar será cancelada, tem certeza disso? (S/N)")
                r = input("").strip().upper()
                if r == "S":
                    ok, msg = VendaController().cancelamento(sessao['id_usuario'])
                    if ok:
                        print("\nSaindo...")
                    else:
                        print(f"\n[ERRO] {msg}")
                    break
                else:
                    print("Voltando...")
                    continue
            else:
                print("\nSaindo...")
                break

if __name__ == "__main__":
    index()