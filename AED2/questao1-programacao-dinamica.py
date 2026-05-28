def troco_bottom_up(moedas, valor):
    dp = [float('inf')] * (valor + 1)
    dp[0] = 0

    for i in range(1, valor + 1):
        for moeda in moedas:
            if moeda <= i:
                dp[i] = min(dp[i], dp[i - moeda] + 1)

    print("\nTabela DP:")
    for i in range(valor + 1):
        print(f"{i}: {dp[i]}")

    return dp[valor]


def troco_top_down(moedas, valor, memo=None):
    if memo is None:
        memo = {}

    if valor == 0:
        return 0

    if valor in memo:
        return memo[valor]

    minimo = float('inf')

    for moeda in moedas:
        if moeda <= valor:
            resultado = troco_top_down(moedas, valor - moeda, memo)
            minimo = min(minimo, resultado + 1)

    memo[valor] = minimo
    return minimo


moedas = [1, 3, 4]

valor = int(input("Digite o valor do troco: "))

print("\nBottom-Up:")
resultado_bottom = troco_bottom_up(moedas, valor)
print("Quantidade mínima de moedas:", resultado_bottom)

print("\nTop-Down:")
resultado_top = troco_top_down(moedas, valor)
print("Quantidade mínima de moedas:", resultado_top)