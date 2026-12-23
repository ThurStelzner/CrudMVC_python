from controller.produtoController import ProdutoController
from functions.conexao import sessao

def cadastro():
    while True:
        try:
            nome = input("Digite o nome do produto: ").strip()
            descricao = input("Descreva o produto: ").strip()
            preco = float(input("Digite o preco do produto: ").strip().replace(",", "."))
            id = sessao['id_usuario']

            ok, msg = ProdutoController().create(
                id,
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
            print("[ERRO] Preço inválido.")
        except Exception as e:
            print(f"[ERRO] {e}.")
if __name__ == "__main__":
    cadastro()
