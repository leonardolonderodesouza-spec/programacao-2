# Exercício 7 - Matrizes
# Gere a Tabela de Pitágoras (tabuada) 10x10, onde cada célula é
# (linha + 1) x (coluna + 1).

tabela = []
for linha in range(10):
    nova_linha = []
    for coluna in range(10):
        nova_linha.append((linha + 1) * (coluna + 1))
    tabela.append(nova_linha)

for linha in tabela:
    for valor in linha:
        print(str(valor).rjust(4), end="")      # cada valor ocupa 4 posições
    print()                                     # pula para a próxima linha
