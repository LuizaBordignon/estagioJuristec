    resposta2 = requests.get(url_dados)

    if resposta2.status_code == 204 or not resposta2.text:
        raise ValueError(f"Sem dados disponíveis para a data: {hoje}")

    medicoes = resposta2.json()