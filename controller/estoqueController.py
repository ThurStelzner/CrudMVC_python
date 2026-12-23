from models.estoque import Estoque

class EstoqueController:
    def create(self, id_produto, quantidade):
        estoque = Estoque(id_produto=id_produto, quantidade=quantidade)

        try:
            estoque.create()
            return True, "Produto cadastrado no estoque com sucesso!"
        except Exception as e:
            return False, str(e)

    def readAll(self):
        try:
            estoque = Estoque().readAll()
            return True, estoque
        except Exception as e:
            return False, str(e)
