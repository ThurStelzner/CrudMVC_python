from functions.conexao import sessao
from controller.userController import UserController
from controller.produtoController import ProdutoController
from view.produto import cadastro
from view.produto import update
from view.produto import delete

def home():
    while True:
        if sessao['id_usuario'] == None:
            print("[ERRO] deve estar logado para acessar home.")
            break

        try:
            print("=====HOME=LOJA=PYTHON=====")
            tipo = UserController().checkType(sessao['id_usuario'])
            if tipo == "admin":
                print(f"Olá, {sessao['nome']} {tipo}")
                print("1. Cadastrar produto")
                print("2. Atualizar produto")
                print("3. Listar produtos")
                print("4. Exluir produto")

                r = input("Escolha um opção: ").strip()

                match r:
                    case "1":
                        cadastro.cadastro()
                    case "2":
                        update.update()
                    case "3":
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
                    case "4":
                        delete.delete()

            elif tipo == "comum":
                print(f"Olá, {sessao['nome']}")

                r = input("Escolha um opção: ")
            else:
                print("Tipo de usuário não encontrado")
                return
        except Exception as e:
            print(f"[ERRO] erro inesperado: {e}")
            

if __name__ == "__main__":
    home()