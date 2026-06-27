import pytest
from unittest.mock import MagicMock

from cart import Carrinho, GatewayPagamento, finalizar_compra


@pytest.fixture
def carrinho_cheio():
    carrinho = Carrinho()
    carrinho.adicionar_item("Camiseta", 49.90, 2)
    carrinho.adicionar_item("Boné", 29.90, 1)
    return carrinho


def test_adicionar_item_calcula_total_corretamente():
    carrinho = Carrinho()
    carrinho.adicionar_item("Caneca", 19.90, 3)
    assert carrinho.total() == pytest.approx(59.70)


def test_adicionar_mesmo_item_soma_quantidade():
    carrinho = Carrinho()
    carrinho.adicionar_item("Caneca", 19.90, 1)
    carrinho.adicionar_item("Caneca", 19.90, 2)
    assert carrinho.total() == pytest.approx(59.70)


def test_adicionar_item_com_quantidade_invalida_levanta_erro():
    carrinho = Carrinho()
    with pytest.raises(ValueError):
        carrinho.adicionar_item("Caneca", 19.90, 0)


def test_remover_item_inexistente_levanta_erro(carrinho_cheio):
    with pytest.raises(KeyError):
        carrinho_cheio.remover_item("Tênis")


def test_remover_item_existente(carrinho_cheio):
    carrinho_cheio.remover_item("Boné")
    assert carrinho_cheio.total() == pytest.approx(99.80)


@pytest.mark.parametrize(
    "preco, quantidade, esperado",
    [
        (10.0, 1, 10.0),
        (10.0, 3, 30.0),
        (15.5, 2, 31.0),
    ],
)
def test_total_com_diferentes_quantidades(preco, quantidade, esperado):
    carrinho = Carrinho()
    carrinho.adicionar_item("Produto", preco, quantidade)
    assert carrinho.total() == pytest.approx(esperado)


def test_finalizar_compra_com_carrinho_vazio_levanta_erro():
    carrinho = Carrinho()
    gateway = GatewayPagamento()
    with pytest.raises(ValueError):
        finalizar_compra(carrinho, gateway)


def test_finalizar_compra_chama_gateway_com_valor_correto(carrinho_cheio):
    gateway_mock = MagicMock()
    gateway_mock.cobrar.return_value = {"status": "aprovado"}

    resultado = finalizar_compra(carrinho_cheio, gateway_mock)

    gateway_mock.cobrar.assert_called_once_with(pytest.approx(129.70))
    assert resultado == {"status": "aprovado"}
