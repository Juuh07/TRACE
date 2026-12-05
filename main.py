from pathlib import Path

from loader import carregar_caso

PASTA_PROJETO = Path(__file__).resolve().parent
FASES = [PASTA_PROJETO / "casos" / "c1.json", PASTA_PROJETO / "casos" / "c2.json"]


def listar_evidencias(caso):
    for numero, evidencia in enumerate(caso.evidencias, start=1):
        marca = "✔" if caso.esta_coletada(evidencia) else " "
        print(f"{numero}. [{marca}] [{evidencia.tipo}] {evidencia.nome}")


def pedir_evidencia(caso, mensagem):
    """Pergunta um número e devolve a evidência. Devolve None se a entrada for inválida."""
    try:
        numero = int(input(mensagem))
    except ValueError:
        print("Digite apenas números.")
        return None
    except EOFError:
        print("Entrada encerrada.")
        return None

    if numero < 1 or numero > len(caso.evidencias):
        print("Essa evidência não existe.")
        return None

    return caso.evidencias[numero - 1]


def ver_caso(caso):
    caso.mostrar_caso()


def examinar_evidencia(caso):
    listar_evidencias(caso)
    evidencia = pedir_evidencia(caso, "Qual evidência deseja examinar? ")
    if evidencia is None:
        return

    print(f"\n{evidencia.nome}")
    print(f"Tipo: {evidencia.tipo}")
    print(f"Horário: {evidencia.timestamp}")
    print(f"Conteúdo: {evidencia.conteudo}")


def coletar_evidencia(caso):
    listar_evidencias(caso)
    evidencia = pedir_evidencia(caso, "Qual evidência deseja coletar? ")
    if evidencia is None:
        return

    if caso.coletar(evidencia):
        print(f"Evidência '{evidencia.nome}' coletada com sucesso!")
    else:
        print(f"Evidência '{evidencia.nome}' já foi coletada.")


def ver_coletadas(caso):
    if not caso.coletadas:
        print("Você ainda não coletou nenhuma evidência.")
        return

    for numero, evidencia in enumerate(caso.coletadas, start=1):
        print(f"{numero}. [{evidencia.tipo}] {evidencia.nome} ({evidencia.timestamp})")


ACOES = {
    "1": ver_caso,
    "2": listar_evidencias,
    "3": examinar_evidencia,
    "4": coletar_evidencia,
    "5": ver_coletadas,
}


def main():
    fase_atual = 0
    caso = carregar_caso(FASES[fase_atual])

    print("TRACE - Digital Forensics Simulator")
    print("Every action leaves a trace.")

    while True:
        print(f"\nFASE {fase_atual + 1} de {len(FASES)}: {caso.nome}")
        print("1. Ver caso")
        print("2. Listar evidências")
        print("3. Examinar evidência")
        print("4. Coletar evidência")
        print("5. Ver evidências coletadas")
        print("9. Próxima fase (temporário)")
        print("0. Sair")
        try:
            escolha = input("> ")
        except EOFError:
            print("\nEncerrando o TRACE.")
            break

        if escolha == "0":
            print("Encerrando o TRACE.")
            break
        elif escolha == "9":
            if fase_atual + 1 < len(FASES):
                fase_atual += 1
                caso = carregar_caso(FASES[fase_atual])
            else:
                print("Você chegou à última fase.")
        elif escolha in ACOES:
            ACOES[escolha](caso)
        else:
            print("Opção inválida.")


if __name__ == "__main__":
    main()
