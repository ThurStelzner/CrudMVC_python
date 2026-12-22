from models.produto import Produto

class ProdutoController:
    def create(self, id_usuario, nome, preco, descricao):
        produto = Produto(id_usuario=id_usuario, nome=nome, preco=preco, descricao=descricao)

        try:
            produto.create()
            return True, "Produto cadastrado com sucesso!"
        except (Exception, ValueError, RuntimeError) as e:
            return False, str(e)

    def update(self, id_produto, id_usuario, nome, preco, descricao):
        produto = Produto(id_produto=id_produto, id_usuario=id_usuario, nome=nome, preco=preco, descricao=descricao)

        try:
            produto.update()
            return True, "Produto atualizado com sucesso!"
        except (Exception, ValueError, RuntimeError) as e:
            return False, str(e)

    def readAll(self):
        produto = Produto()

        try:
            produtos = produto.readAll()
            return True, produtos
        except (RuntimeError) as e:
            return False, str(e)