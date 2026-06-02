from collections import deque


def verificar_conexo(grafo, inicio):
    visitados = set()
    fila = deque([inicio])

    while fila:
        vertice = fila.popleft()

        if vertice not in visitados:
            visitados.add(vertice)

            for vizinho in grafo[vertice]:
                if vizinho not in visitados:
                    fila.append(vizinho)

    if len(visitados) == len(grafo):
        return "Conexo"
    else:
        return "Não conexo"


grafo = {
    "A": ["B", "C"],
    "B": ["D"],
    "C": [],
    "D": []
}

inicio = input("Digite o vértice inicial: ")

resultado = verificar_conexo(grafo, inicio)

print("\nResultado:", resultado)