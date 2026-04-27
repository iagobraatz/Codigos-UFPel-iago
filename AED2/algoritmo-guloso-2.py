def cobertura_minima(L, intervalos):
    intervalos.sort()
    
    resultado = []
    i = 0
    n = len(intervalos)
    atual = 0

    while atual < L:
        melhor_fim = atual
        
        while i < n and intervalos[i][0] <= atual:
            melhor_fim = max(melhor_fim, intervalos[i][1])
            melhor_intervalo = intervalos[i]
            i += 1

        if melhor_fim == atual:
            return None

        resultado.append(melhor_intervalo)
        atual = melhor_fim

    return resultado


# entrada do problema
L = 10
intervalos = [(0, 3), (2, 5), (4, 7), (6, 10), (8, 10)]

res = cobertura_minima(L, intervalos)

if res:
    print("Intervalos escolhidos:", res)
    print("Quantidade mínima:", len(res))
else:
    print("Não é possível cobrir o intervalo.")