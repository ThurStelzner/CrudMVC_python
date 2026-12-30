from model.venda import Venda

class VendaController:
    def verificar(self, id_estoque):
        try:
            produto = Venda().verificar(id_estoque=id_estoque)
            if produto is None:
                return False, "Produto não encontrado no estoque."
            return True, produto
        except Exception as e:
            return False, str(e)

    def create(self, id_usuario):
        try:
            venda_id = Venda(id_usuario=id_usuario).create()
            return True, venda_id
        except Exception as e:
            return False, str(e)

    def getEstado(self, id_usuario):
        try:
            estado = Venda(id_usuario=id_usuario).getEstado()
            return True, estado
        except Exception as e:
            return False, str(e)

    def cancelamento(self, id_usuario):
        try:
            Venda(id_usuario=id_usuario).cancelamento()
            return True, "Venda cancelada com sucesso!"
        except Exception as e:
            return False, str(e)

    def adicionarItem(self, id_usuario, id_estoque, quantidade):
        try:
            Venda(id_usuario=id_usuario, id_estoque=id_estoque, quantidade=quantidade).adicionarItem()
            return True, "Item adicionado ao carrinho com sucesso!"
        except Exception as e:
            return False, str(e)

    def listarItens(self, id_usuario):
        try:
            itens = Venda(id_usuario=id_usuario).listarItens()
            return True, itens
        except Exception as e:
            return False, str(e)

    def finalizarCompra(self, id_usuario):
        try:
            Venda(id_usuario=id_usuario).finalizarCompra()
            return True, "Compra finalizada com sucesso!"
        except Exception as e:
            return False, str(e)
