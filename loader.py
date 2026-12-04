import json
from models import Caso, Evidencia

def carregar_caso(caminho):
    with open(caminho, encoding="utf-8") as arquivo:
        dados = json.load(arquivo)

    # 1. montar a lista de Evidencia a partir de dados["evidencias"]
    # 2. devolver um Caso com os campos de dados
    evidencias = [Evidencia(**evidencia) for evidencia in dados["evidencias"]]
    caso = Caso(
        nome=dados["nome"],
        narrativa=dados["narrativa"],
        objetivo=dados["objetivo"],
        evidencias=evidencias
    )
    return caso