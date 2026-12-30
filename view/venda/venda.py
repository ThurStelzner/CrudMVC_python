from controller.vendaController import VendaController
from functions.conexao import sessao

def carrinho():
    while True:
        ok, itens = VendaController().listarItens(sessao['id_usuario'])

        if not ok:
            print(f"[ERRO] {itens}")
            return

        if not itens:
            print("[ALERTA] Seu carrinho está vazio.")
            return

        print("=====CARRINHO=====")
        total = 0
        for item in itens:
            print(f"Nome: {item['nome']}")
            print(f"Quantidade: {item['quantidade']}")
            print(f"Preço unitário: R${item['preco_unidade']:.2f}")
            print(f"Subtotal: R${item['subtotal']:.2f}")
            print("-" * 30)
            total += item['subtotal']
        print(f"TOTAL: R${total:.2f}")

        print("1. Finalizar compra")
        print("2. Cancelar venda")
        print("0. Voltar")
        op = input("Escolha uma opção: ").strip()

        if op == "0":
            print("Voltando...")
            return
        elif op == "1":
            r = input("Confirmar finalização da compra? (S/N): ").strip().upper()
            if r == "S":
                ok, msg = VendaController().finalizarCompra(sessao['id_usuario'])
                if ok:
                    print(f"[SUCESSO] {msg}")
                    return
                else:
                    print(f"[ERRO] {msg}")
            else:
                print("Voltando...")
        elif op == "2":
            r = input("Tem certeza que deseja cancelar a venda? (S/N): ").strip().upper()
            if r == "S":
                ok, msg = VendaController().cancelamento(sessao['id_usuario'])
                if ok:
                    print(f"[SUCESSO] {msg}")
                    return
                else:
                    print(f"[ERRO] {msg}")
            else:
                print("Voltando...")
        else:
            print("[ERRO] Opção inválida.")
