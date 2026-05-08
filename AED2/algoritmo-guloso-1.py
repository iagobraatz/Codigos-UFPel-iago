def minimo_paradas(distancia_total, alcance_max, postos):
    postos = postos + [distancia_total]
    
    posicao_atual = 0
    paradas = 0
    i = 0
    n = len(postos)

    while posicao_atual + alcance_max < distancia_total:
        ultima_posicao = posicao_atual

        while i < n and postos[i] <= posicao_atual + alcance_max:
            ultima_posicao = postos[i]
            i += 1
        if ultima_posicao == posicao_atual:
            return -1

        posicao_atual = ultima_posicao
        paradas += 1

    return paradas


# entrada do problema
distancia_total = 25
alcance_max = 10
postos = [5, 10, 15, 20]

resultado = minimo_paradas(distancia_total, alcance_max, postos)

print("Número mínimo de paradas:", resultado)



"""
- qual é a escolha gulosa realizada;
Sempre parar no posto mais distante possível que ainda esteja dentro do alcance do carro.

- por que essa escolha não compromete a solução ótima;
Se parar antes do necessário, em um posto mais próximo:
reduz seu alcance futuro
pode acabar precisando de mais paradas depois
Já ao ir o mais longe possível:
maximiza o trecho percorrido a cada parada
minimiza o número total de paradas

- (opcional) um argumento por troca ou exemplo ilustrativo.
Supondo que exista uma solução ótima que não escolhe o posto mais distante possível.
Podemos trocar essa escolha por um posto mais distante que tá dentro do alcance
Isso não aumenta o número de paradas e pode até reduzir
Logo, existe uma solução ótima que segue a estratégia gulosa.
"""