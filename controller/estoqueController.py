from model.estoque import Estoque

class EstoqueController:
    def create(self, id_produto, quantidade):
        estoque = Estoque(id_produto=id_produto, quantidade=quantidade)

        try:
            estoque.create()
            return True, "Produto cadastrado no estoque com sucesso!"
        except Exception as e:
            return False, str(e)

    def update(self, id_estoque, quantidade):
        estoque = Estoque(id_estoque=id_estoque, quantidade=quantidade)

        try:
            estoque.update()
            return True, "Estoque atualizado com sucesso!"
        except Exception as e:
            return False, str(e)

    def delete(self, id_estoque, conf):
        estoque = Estoque(id_estoque=id_estoque)

        try:
            estoque.delete(conf)
            return True, "Item excluido do estoque com sucesso!"
        except Exception as e:
            return False, str(e)

    def readAll(self):
        try:
            estoque = Estoque().readAll()
            return True, estoque
        except Exception as e:
            return False, str(e)

    def readProducts(self):
        try:
            produtos = Estoque().readProducts()
            return True, produtos
        except Exception as e:
            return False, str(e)

    def buscar(self, item):
        try:
            produtos = Estoque().buscar(item=item)
            return True, produtos
        except Exception as e:
            return False, str(e)
