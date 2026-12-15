# Exercício 5 - Funções: CRUD de alunos com funções
# A lista é passada como parâmetro para as funções, sem variável global

def criar(lista, nome):
    lista.append(nome)


def listar(lista, titulo="Alunos"):
    # Se ninguém informar o título, ele vale "Alunos"
    print(f"\n--- {titulo} ---")
    if len(lista) == 0:
        print("A lista está vazia.")
    for i in range(len(lista)):
        print(f"{i + 1}. {lista[i]}")


def buscar(lista, nome):
    # Devolve o índice do aluno ou -1 se ele não estiver na lista
    if nome in lista:
        return lista.index(nome)
    return -1


def atualizar(lista, i, novo):
    lista[i] = novo


def excluir(lista, i):
    return lista.pop(i)         # remove e devolve o nome removido


def menu():
    alunos = []                 # variável local: só existe dentro do menu

    while True:
        print("\n===== CADASTRO DE ALUNOS =====")
        print("1 - Criar")
        print("2 - Listar")
        print("3 - Buscar")
        print("4 - Atualizar")
        print("5 - Excluir")
        print("0 - Sair")
        opcao = input("Opção: ").strip()

        if opcao == "1":
            nome = input("Nome do aluno: ").strip()
            criar(alunos, nome)
            print(f"[OK] {nome} foi cadastrado(a).")

        elif opcao == "2":
            listar(alunos)

        elif opcao == "3":
            nome = input("Nome para buscar: ").strip()
            i = buscar(alunos, nome)
            if i == -1:
                print(f"[AVISO] {nome} não está na lista.")
            else:
                print(f"[OK] {nome} está no índice {i}.")

        elif opcao == "4":
            nome = input("Nome para atualizar: ").strip()
            i = buscar(alunos, nome)
            if i == -1:
                print(f"[AVISO] {nome} não está na lista.")
            else:
                novo = input("Novo nome: ").strip()
                atualizar(alunos, i, novo)
                print(f"[OK] {nome} agora é {novo}.")

        elif opcao == "5":
            nome = input("Nome para excluir: ").strip()
            i = buscar(alunos, nome)
            if i == -1:
                print(f"[AVISO] {nome} não está na lista.")
            else:
                removido = excluir(alunos, i)
                print(f"[OK] {removido} foi excluído(a).")

        elif opcao == "0":
            print("Programa encerrado.")
            break

        else:
            print("[ERRO] Opção inválida.")


menu()
