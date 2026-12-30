from controller.vendaController import VendaController
from controller.estoqueController import EstoqueController
from functions.conexao import sessao

def lista():
    filtro = None
    while True:
        try:
            print("=====PRODUTOS=DA=LOJA=====")
            if filtro is not None:
                ok, produtos = EstoqueController().buscar(filtro)
            else:
                ok, produtos = EstoqueController().readAll()

            if not ok:
                print(f"[ERRO] {produtos}")
                filtro = None
                continue

            if not produtos:
                print(f"[ALERTA] Nenhum produto encontrado.")
                filtro = None
                continue

            if ok:
                for produto in produtos:
                    print(f"ID: {produto['id_estoque']}")
                    print(f"Nome: {produto['nome']}")
                    print(f"Descrição: {produto['descricao']}")
                    print(f"Quantidade em estoque: {produto['quantidade']}")
                    print("=" * 26)

            print("[--Escolha um ID para adicionar no carrinho, escreva um nome ou descrição para pesquisar--]")
            print("-Digite (tudo) para listar todos")
            print("-Digite (0) para sair")
            op = input("Busque ou selecione: ").strip()

            if op == "0":
                print("Saindo...")
                return
            elif op.isdigit():
                id_estoque = int(op)
                ok, verify = VendaController().verificar(id_estoque)

                if not ok:
                    print(f"[ERRO] {verify}")
                    continue

                if verify['quantidade'] <= 0:
                    print("[ALERTA] Produto sem estoque disponível.")
                    continue

                print(f"Deseja adicionar o produto {verify['nome']} ao carrinho? (S/N)")
                r = input().strip()

                if r.upper() != "S":
                    print("Voltando...")
                    continue

                try:
                    quantidade = int(input(f"Digite a quantidade (máx. {verify['quantidade']}): ").strip())
                except ValueError:
                    print("[ERRO] Quantidade inválida.")
                    continue

                ok, msg = VendaController().adicionarItem(
                    sessao['id_usuario'],
                    id_estoque,
                    quantidade
                )

                if ok:
                    print(f"[SUCESSO] {msg}")
                else:
                    print(f"[ERRO] {msg}")
            elif op.lower() == "tudo":
                filtro = None
            else:
                filtro = op
        except ValueError:
            print(f"[ERRO] Valor inválido.")
        except Exception as e:
            print(f"[ERRO] {e}")
