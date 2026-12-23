from view.estoque import cadastro

def home():
    while True:
        try:
            print("=====ESTOQUE=====")
            print("1. Inserir produto ao estoque")
            print("=" * 17)

            r = input("Escolha uma opção: ").strip()

            match r:
                case "1":
                    cadastro.cadastro()
        except Exception as e:
            print(f"[ERRO] Erro inesperado: {e}")

if __name__ == "__main__":
    home()