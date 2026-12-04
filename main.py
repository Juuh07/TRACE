from loader import carregar_caso

caso = carregar_caso("casos/c1.json")

caso.mostrar_caso()
print(caso.evidencias[0])