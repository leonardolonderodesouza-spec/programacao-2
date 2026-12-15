# Exercício 9 - Arquivos: gravando 1 dicionário em um arquivo .txt

import os

# O aluno.txt fica na mesma pasta deste programa
PASTA = os.path.dirname(os.path.abspath(__file__))
ARQUIVO = os.path.join(PASTA, "aluno.txt")

aluno = {
    "nome": "Maria",
    "idade": 17,
    "turma": "3A",
}

# Gravar: o items() entrega a chave e o valor juntos
with open(ARQUIVO, "w", encoding="utf-8") as arquivo:
    for chave, valor in aluno.items():
        arquivo.write(f"{chave}: {valor}\n")

# Ler de volta para conferir o que foi gravado
with open(ARQUIVO, "r", encoding="utf-8") as arquivo:
    print("Conteúdo do aluno.txt:")
    print(arquivo.read())
