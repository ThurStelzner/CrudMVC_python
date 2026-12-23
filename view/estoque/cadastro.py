from controller.estoqueController import EstoqueController
from controller.produtoController import ProdutoController

def cadastro():
    while True:
        try:
            ok, produtos = ProdutoController().readAll()
            
            if not produtos:
                print(f"[ALERTA] Nenhum produto cadastrado ainda.")
                continue

            if ok:
                for produto in produtos:
                    print("=" * 30)
                    print(f"ID: {produto['id_produto']}")
                    print(f"Nome: {produto['nome']}")
                    print(f"Descrição: {produto['descricao']}")
                    print(f"Preço: {produto['preco']}")
                    print(f"Atualizado por: {produto['nome_usuario']}")
                    print(f"Criado Em: {produto['criado_em']}")
                print("=" * 30)
            else:
                print(f"[ERRO] {produtos}")

            id = int(input("Digite o ID do produto para adicionar ao estoque: "))
            quantidade = int(input("Digite a quantidade de produtos para o estoque: "))

            ok, msg = EstoqueController().create(
                id,
                quantidade,
            )

            if ok:
                print(f"[SUCESSO] {msg}")
                return
            else:
                print(f"[ERRO] {msg}")
        except ValueError:
            print(f"[ERRO] Valor inserido é inválido.")
        except Exception as e:
            print(f"[ERRO] {e}")

if __name__ == "__main__":
    cadastro()