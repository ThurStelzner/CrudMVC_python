from view.estoque import cadastro
from view.estoque import update
from view.estoque import delete 
from controller.estoqueController import EstoqueController

def home():
    while True:
        try:
            print("=====ESTOQUE=====")
            print("1. Inserir produto ao estoque")
            print("2. Atualizar produtos em estoque")
            print("3. Listar produtos em estoque")
            print("4. Excluir produto em estoque")
            print("0. Voltar")
            print("=" * 17)

            r = input("Escolha uma opção: ").strip()

            match r:
                case "1":
                    cadastro.cadastro()
                case "2":
                    update.update()
                case "3":
                    ok, estoque = EstoqueController().readAll()

                    if not estoque:
                        print("[ALERTA] Nenhum item cadastrado no estoque.")

                    if ok:
                        for item in estoque:
                            print("-" * 100)
                            print(f"Nome: {item['nome']} | Quantidade: {item['quantidade']} | Preço(uni): R${item['preco']} | Total: R${item['preco'] * item['quantidade']} | Criado Em: {item['criado_em']}")
                            print("-" * 100)
                    else:
                        print(f"[ERRO] {estoque}")
                case "4":
                    delete.delete()
                case "0":
                    print("Voltando...")
                    return
                case _:
                    print("[ERRO] Opção inválida.")
        except Exception as e:
            print(f"[ERRO] Erro inesperado: {e}")

if __name__ == "__main__":
    home()