import requests
import time

BASE_URL = "https://jsonplaceholder.typicode.com"


# CT01 - Cadastro de Seleção (POST)
def test_cadastro_selecao():
    dados = {
        "title": "Brasil",
        "body": "Grupo G - 5 Titulos",
        "userId": 1
    }

    resposta = requests.post(f"{BASE_URL}/posts", json=dados)

    assert resposta.status_code == 201

    corpo = resposta.json()

    assert corpo["title"] == dados["title"]
    assert corpo["body"] == dados["body"]
    assert corpo["userId"] == dados["userId"]


# CT02 - Busca de seleção inexistente
def test_busca_inexistente():
    resposta = requests.get(f"{BASE_URL}/posts/999999")

    # Conforme solicitado no PDF
    assert resposta.status_code == 404


# CT03 - Validação de contrato (tipos)
def test_validacao_contrato():
    resposta = requests.get(f"{BASE_URL}/posts/1")

    assert resposta.status_code == 200

    dados = resposta.json()

    assert isinstance(dados["id"], int)
    assert isinstance(dados["title"], str)
    assert isinstance(dados["body"], str)


# CT04 - Tempo de resposta (SLA)
def test_tempo_resposta_sla():
    inicio = time.perf_counter()

    resposta = requests.get(f"{BASE_URL}/posts")

    fim = time.perf_counter()

    tempo_ms = (fim - inicio) * 1000

    assert resposta.status_code == 200

    # SLA máximo de 500 ms
    assert tempo_ms < 500, f"Tempo de resposta: {tempo_ms:.2f} ms"