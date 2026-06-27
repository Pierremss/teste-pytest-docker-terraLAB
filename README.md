# Teste de carrinho de compras com Pytest e Docker

Projeto simples para praticar Pytest (fixtures, parametrização, exceções e mocks)
e Docker (containerizar a execução dos testes), feito durante a Sprint 5 do
processo seletivo de QA trainee na TerraLAB.

## O que tem aqui

- `cart.py`: lógica de um carrinho de compras (adicionar item, remover item,
  calcular total) e uma função de finalização de compra que depende de um
  gateway de pagamento.
- `tests/test_cart.py`: suíte de testes em Pytest cobrindo:
  - cálculo de total e soma de quantidades
  - `pytest.raises` para validar erros esperados (quantidade inválida, item
    inexistente, carrinho vazio)
  - `@pytest.fixture` para reaproveitar um carrinho já preenchido
  - `@pytest.mark.parametrize` para testar várias combinações de preço e
    quantidade sem duplicar função
  - `unittest.mock.MagicMock` para simular o gateway de pagamento sem fazer
    uma chamada real
- `Dockerfile`: builda uma imagem Python 3.11 slim, instala o Pytest e roda a
  suíte de testes ao subir o container.

## Como rodar localmente (sem Docker)

```bash
pip install -r requirements.txt
pytest -v
```

## Como rodar com Docker

```bash
docker build -t cart-pytest-docker .
docker run --rm cart-pytest-docker
```

O container já roda os testes automaticamente ao subir (`CMD ["pytest", "-v"]`),
então o `docker run` mostra a saída dos testes e encerra o container ao final.
