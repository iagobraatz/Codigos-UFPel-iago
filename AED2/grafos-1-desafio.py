def consulta_ligacoes_intervalo(grafo, p1, p2):
    encontrou = False

    for origem in grafo:
        for destino, peso in grafo[origem]:
            if p1 <= peso <= p2:
                print(f"{origem} -> {destino} ({peso})")
                encontrou = True

    if not encontrou:
        print("Nenhuma aresta encontrada nesse intervalo.")


grafo = {
    "A": [("B", 5), ("C", 3)],
    "B": [("D", 5)],
    "C": [("D", 2)],
    "D": []
}

p1 = int(input("Peso mínimo: "))
p2 = int(input("Peso máximo: "))

print("\nArestas encontradas:")
consulta_ligacoes_intervalo(grafo, p1, p2)