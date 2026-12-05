import json
from pathlib import Path

from models import Caso, Evidencia


def carregar_caso(caminho: str | Path) -> Caso:
    caminho = Path(caminho)
    with caminho.open(encoding="utf-8") as arquivo:
        dados = json.load(arquivo)

    evidencias = [Evidencia(**evidencia) for evidencia in dados["evidencias"]]
    return Caso(
        nome=dados["nome"],
        narrativa=dados["narrativa"],
        objetivo=dados["objetivo"],
        evidencias=evidencias
    )
