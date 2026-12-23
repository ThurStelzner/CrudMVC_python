from controller.produtoController import ProdutoController

def delete():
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

            id = int(input("Escolha o ID pro produto para ser excluido: ").strip())
            conf = input("Digite EXCLUIR para confirmar a exclusão: ").strip()

            ok, msg = ProdutoController().delete(id, conf)

            if ok:
                print(f"[SUCESSO] {msg}")
                return
            else: 
                print(f"[ERRO] {msg}")

        except Exception as e:
            print(f"[ERRO] {e}")

if __name__ == "__main__":
    delete() 