def consulta_ligacoes(grafo, peso):
    encontrou = False

    for origem in grafo:
        for destino, peso_aresta in grafo[origem]:
            if peso_aresta == peso:
                print(f"{origem} -> {destino} ({peso_aresta})")
                encontrou = True

    if not encontrou:
        print("Nenhuma aresta encontrada com esse peso.")


grafo = {
    "A": [("B", 5), ("C", 3)],
    "B": [("D", 5)],
    "C": [("D", 2)],
    "D": []
}

peso = int(input("Digite o peso a ser consultado: "))

print("\nArestas encontradas:")
consulta_ligacoes(grafo, peso)