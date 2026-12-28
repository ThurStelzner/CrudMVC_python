from controller.vendaController import VendaController
from controller.estoqueController import EstoqueController

def lista():
    try:
        print("=====PRODUTOS=DA=LOJA=====")
        ok, produtos = EstoqueController().readAll()

        if not produtos:
            print(f"[ALERTA] Nenhum produto na lista.")
            return
        if ok:
            for produto in produtos:
                print(f"ID: {produto['id_estoque']}")
                print(f"Nome: {produto['nome']}")
                print(f"Descrição: {produto['descricao']}")
                print(f"Quantidade em estoque: {produto['quantidade']}")
                print("=" * 26)
        else:
            print(f"[ERRO] {produtos}")
    except Exception as e:
        raise e