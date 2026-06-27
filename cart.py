class Carrinho:
    def __init__(self):
        self.itens = {}

    def adicionar_item(self, nome, preco, quantidade=1):
        if quantidade <= 0:
            raise ValueError("A quantidade deve ser maior que zero")

        if nome in self.itens:
            preco_atual, quantidade_atual = self.itens[nome]
            self.itens[nome] = (preco_atual, quantidade_atual + quantidade)
        else:
            self.itens[nome] = (preco, quantidade)

    def remover_item(self, nome):
        if nome not in self.itens:
            raise KeyError(f"Item '{nome}' não está no carrinho")
        del self.itens[nome]

    def total(self):
        return sum(preco * quantidade for preco, quantidade in self.itens.values())

    def esta_vazio(self):
        return len(self.itens) == 0


class GatewayPagamento:
    def cobrar(self, valor):
        # Em produção, aqui aconteceria uma chamada HTTP real a um serviço de pagamento.
        raise NotImplementedError("Integração real de pagamento não implementada")


def finalizar_compra(carrinho, gateway):
    if carrinho.esta_vazio():
        raise ValueError("Não é possível finalizar a compra com o carrinho vazio")

    valor_total = carrinho.total()
    return gateway.cobrar(valor_total)
