from controller.estoqueController import EstoqueController

def update():
    while True:
        ok, estoque = EstoqueController().readAll()

        if not estoque:
            print("[ALERTA] Nenhum item cadastrado no estoque.")

        if ok:
            for item in estoque:
                print("-" * 100)
                print(f"ID: {item['id_estoque']} | Nome: {item['nome']} | Quantidade: {item['quantidade']} | Preço(uni): R${item['preco']} | Total: R${item['preco'] * item['quantidade']} | Criado Em: {item['criado_em']}")
                print("-" * 100)
        else:
            print(f"[ERRO] {estoque}")

        try:
            id = int(input("Digite o ID do item que deseja modificar: ").strip())
            quantidade = int(input("Digite a nova quantidade do produto em estoque: ").strip())

            ok, msg = EstoqueController().update(
                id,
                quantidade,
            )

            if ok:
                print(f"[SUCESSO] {msg}")
                return
            else:
                print(f"[ERRO] {msg}")
                return
        except ValueError:
            print(f"[ERRO] Valor inválido.")

if __name__ == "__main__":
    update()