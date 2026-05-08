def escalonamento_tarefas(tarefas):
    tarefas.sort(key=lambda x: x[2], reverse=True)

    max_prazo = max(t[1] for t in tarefas)

    agenda = [None] * (max_prazo + 1)

    lucro_total = 0

    for tarefa in tarefas:
        id_tarefa, prazo, lucro = tarefa

        for dia in range(prazo, 0, -1):
            if agenda[dia] is None:
                agenda[dia] = tarefa
                lucro_total += lucro
                break

    return agenda, lucro_total 


# entrada
tarefas = [
    ('A', 2, 100),
    ('B', 1, 19),
    ('C', 2, 27),
    ('D', 1, 25),
    ('E', 3, 15)
]

agenda, lucro = escalonamento_tarefas(tarefas)

print("Agenda de trabalho:")
for dia in range(1, len(agenda)):
    if agenda[dia]:
        print(f"Dia {dia}: Projeto {agenda[dia][0]}")
    else:
        print(f"Dia {dia}: Livre")

print("Lucro total:", lucro)