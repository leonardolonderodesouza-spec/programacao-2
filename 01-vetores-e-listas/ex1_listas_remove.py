# Exercício 1 - Listas: criar, inserir, buscar e excluir
# Usa append(), insert(), in, index() e remove()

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

# Excluir um valor escolhido previamente (aqui no código)
valor_excluir = 20
numeros.remove(valor_excluir)
print(f"O valor {valor_excluir} foi excluído.")
print("Lista final:", numeros)
