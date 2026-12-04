from dataclasses import dataclass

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

    def mostrar_caso(self):
        print(f"Caso: {self.nome}")
        print(f"Narrativa: {self.narrativa}")
        print(f"Objetivo: {self.objetivo}")
        print("Evidências:")
        for evidencia in self.evidencias:
            print(f"- [{evidencia.tipo}] {evidencia.nome} ({evidencia.timestamp})")
