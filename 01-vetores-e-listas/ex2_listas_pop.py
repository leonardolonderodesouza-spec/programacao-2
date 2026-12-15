# Exercício 2 - Listas: criar, inserir, buscar e excluir
# Igual ao exercício 1, mas o usuário escolhe o que excluir e usamos pop()

# Criar
numeros = []

# Inserir
numeros.append(10)
numeros.append(20)
numeros.append(30)
numeros.append(40)
numeros.insert(0, 5)            # coloca o 5 na posição 0
numeros.insert(3, 25)           # coloca o 25 na posição 3
print("Lista:", numeros)

# Buscar
valor = int(input("Digite um valor para buscar: "))
if valor in numeros:
    print(f"O valor {valor} está no índice {numeros.index(valor)}.")
else:
    print(f"O valor {valor} não existe na lista.")

# Excluir um valor escolhido pelo usuário
valor_excluir = int(input("Digite um valor para excluir: "))
if valor_excluir in numeros:
    posicao = numeros.index(valor_excluir)
    print(f"O valor {valor_excluir} está na posição {posicao}.")
    excluido = numeros.pop(posicao)     # pop() remove e devolve o valor
    print(f"Valor excluído: {excluido}")
else:
    print(f"O valor {valor_excluir} não existe na lista. Nada foi excluído.")

print("Lista final:", numeros)
