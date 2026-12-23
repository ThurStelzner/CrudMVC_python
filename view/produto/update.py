from controller.produtoController import ProdutoController
from functions.conexao import sessao

def update():
    while True:
        try:
            ok, produtos = ProdutoController().readAll()

            if ok:
                if not produtos:
                    print(f"[ALERTA] Nenhum produto cadastrado ainda.")
                    return
                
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
                return

            id = int(input("Digite o ID do produto: ").strip())
            nome = input("Digite o nome do produto: ").strip()
            descricao = input("Descreva o produto: ").strip()
            preco = float(input("Digite o preco do produto: ").strip().replace(",", "."))

            ok, msg = ProdutoController().update(
                id,
                sessao['id_usuario'],
                nome, 
                preco,
                descricao,
            )

            if ok:
                print(f"[SUCESSO] {msg}")
                return
            else:
                print(f"[ERRO] {msg}")
        except ValueError:
            print(f"[ERRO] Valor inválido.")

if __name__ == "__main__":
    update()