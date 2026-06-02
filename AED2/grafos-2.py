from collections import deque


def bfs(grafo, inicio):
    visitados = set()
    fila = deque([inicio])

    print("Ordem de visitação BFS:")

    while fila:
        vertice = fila.popleft()

        if vertice not in visitados:
            print(vertice, end=" ")
            visitados.add(vertice)

            for vizinho in grafo[vertice]:
                if vizinho not in visitados:
                    fila.append(vizinho)

    print()


def dfs(grafo, inicio):
    visitados = set()
    pilha = [inicio]

    print("Ordem de visitação DFS:")

    while pilha:
        vertice = pilha.pop()

        if vertice not in visitados:
            print(vertice, end=" ")
            visitados.add(vertice)

            for vizinho in reversed(grafo[vertice]):
                if vizinho not in visitados:
                    pilha.append(vizinho)

    print()


grafo = {
    "A": ["B", "C"],
    "B": ["D", "E"],
    "C": ["F", "G"],
    "D": [],
    "E": [],
    "F": [],
    "G": []
}

inicio = input("Digite o vértice inicial: ")

print()
bfs(grafo, inicio)
dfs(grafo, inicio)