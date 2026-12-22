from controller.produtoController import ProdutoController
from functions.conexao import sessao

def update():
    while True:
        try:
            ok, produtos = ProdutoController().readAll()

            for produto in produtos:
                print(f"ID: {produto['id_produto']}")
                print(f"Nome: {produto['nome']}")
                print(f"Descrição: {produto['descricao']}")
                print(f"Preço: {produto['preco']}")

            id = int(input("Digite o ID do produto: "))
            nome = input("Digite o nome do produto: ").strip()
            descricao = input("Descreva o produto: ").strip()
            preco = float(input("Digite o preco do produto: ").strip())

            ok, msg = ProdutoController().update(
                id,
                sessao['id_usuario'],
                nome, 
                preco,
                descricao,
            )

            if ok:
                print(f"[SUCESSO] {msg}")
            else:
                print(f"[ERRO] {msg}")
        except (ValueError):
            print(f"[ERRO] Valor inválido.")

if __name__ == "__main__":
    update()