import requests
from datetime import date, timedelta
from difflib import SequenceMatcher


def coletar_dados_inmet(municipio, uf):

    resposta = requests.get("https://apitempo.inmet.gov.br/estacoes/T", timeout=15)
    estacoes = resposta.json()


    estacoes_do_estado = []
    for estacao in estacoes:
        if estacao.get("SG_ESTADO", "").upper() == uf.upper():
            estacoes_do_estado.append(estacao)


    melhor_estacao = None
    melhor_nota = -1

    for estacao in estacoes_do_estado:
        nota = SequenceMatcher(None, municipio.upper(), estacao["DC_NOME"].upper()).ratio()
        if nota > melhor_nota:
            melhor_nota = nota
            melhor_estacao = estacao

    codigo = melhor_estacao["CD_ESTACAO"]
    print("Estacao escolhida:", melhor_estacao["DC_NOME"], "- codigo:", codigo)

    hoje = date.today().strftime("%Y-%m-%d")
    ontem = (date.today() - timedelta(days=1)).strftime("%Y-%m-%d")

    url_hoje = "https://apitempo.inmet.gov.br/estacao/" + hoje + "/" + hoje + "/" + codigo
    resposta = requests.get(url_hoje, timeout=15)

    if resposta.status_code == 204 or not resposta.text.strip():
        print("Sem dados hoje, buscando ontem...")
        url_ontem = "https://apitempo.inmet.gov.br/estacao/" + ontem + "/" + ontem + "/" + codigo
        resposta = requests.get(url_ontem, timeout=15)

    medicoes = resposta.json()

    resultado = {}

    for medicao in medicoes:
        hora = medicao.get("HR_MEDICAO")
        temp = medicao.get("TEM_INS")
        umid = medicao.get("UMD_INS")

        if hora is None or temp is None or umid is None:
            continue

        hora_formatada = str(hora).zfill(4)     
        hora_formatada = hora_formatada[:2] + ":" + hora_formatada[2:]  

        resultado[hora_formatada] = (float(temp), float(umid))

    return resultado


# Teste
if __name__ == "__main__":
    dados = coletar_dados_inmet("Belo Horizonte", "MG")

    for hora, (temp, umid) in sorted(dados.items()):
        print(hora, "->", temp, "C |", umid, "%")