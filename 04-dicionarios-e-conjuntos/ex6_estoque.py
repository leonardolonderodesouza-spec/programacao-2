# Exercício 6 - Dicionário: estoque da papelaria
# Cada chave é um produto e cada valor é a quantidade

# Criação do estoque
estoque = {"lápis": 50, "caneta": 30, "borracha": 20}
print("Estoque inicial:", estoque)

# Atualização: a mesma forma serve para inserir e para alterar
estoque["caderno"] = 15         # a chave não existe: insere
estoque["caneta"] = 45          # a chave já existe: altera
print("Estoque atualizado:", estoque)

# Consulta
produto = input("\nDigite o nome de um produto: ").strip().lower()
if produto in estoque:
    print(f"Há {estoque[produto]} unidades de {produto}.")
else:
    print(f"O produto {produto} não foi encontrado.")

# Remoção: pop() remove o item e devolve a quantidade dele
quantidade = estoque.pop("borracha")
print(f"\nBorracha removida do estoque. Quantidade removida: {quantidade}")

# Relatório final
print("\n--- Relatório final ---")
for produto, quantidade in estoque.items():
    print(f"{produto}: {quantidade}")
print("Total de itens em estoque:", sum(estoque.values()))
