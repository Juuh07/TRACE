from dataclasses import dataclass, field


@dataclass
class Evidencia:
    nome: str
    tipo: str
    timestamp: str
    conteudo: str


@dataclass
class Caso:
    nome: str
    narrativa: str
    objetivo: str
    evidencias: list[Evidencia]
    coletadas: list[Evidencia] = field(default_factory=list)

    def mostrar_caso(self):
        print(f"Caso: {self.nome}")
        print(f"Narrativa: {self.narrativa}")
        print(f"Objetivo: {self.objetivo}")
        print(f"Evidências: {len(self.evidencias)} | coletadas: {len(self.coletadas)}")

    def esta_coletada(self, evidencia):
        return evidencia in self.coletadas

    def coletar(self, evidencia):
        """Devolve True se coletou agora, False se já estava coletada."""
        if evidencia not in self.evidencias:
            return False
        if self.esta_coletada(evidencia):
            return False
        self.coletadas.append(evidencia)
        return True
