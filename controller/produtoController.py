from models.produto import Produto

class ProdutoController:
    def create(self, id_usuario, nome, preco, descricao):
        produto = Produto(id_usuario=id_usuario, nome=nome, preco=preco, descricao=descricao)

        try:
            produto.create()
            return True, "Produto cadastrado com sucesso!"
        except (Exception, ValueError) as e:
            return False, str(e)