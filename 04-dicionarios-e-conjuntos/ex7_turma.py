# Exercício 7 - Dicionários: gerenciador de turma
# Cada aluno é um dicionário; a turma é uma lista de dicionários
# A matrícula identifica o aluno e não pode se repetir

def buscar(turma, matricula):
    # Devolve o dicionário do aluno ou None se não encontrar
    for aluno in turma:
        if aluno["matricula"] == matricula:
            return aluno
    return None


def mostrar(aluno):
    print(f"Matrícula: {aluno['matricula']} | Nome: {aluno['nome']} | "
          f"Idade: {aluno['idade']} | Curso: {aluno['curso']} | "
          f"Módulo: {aluno['modulo']} | "
          f"Matéria preferida: {aluno['materia_preferida']}")


def cadastrar(turma):
    matricula = input("Matrícula: ").strip()
    if buscar(turma, matricula) is not None:
        print(f"[AVISO] A matrícula {matricula} já está cadastrada.")
        return

    aluno = {
        "matricula": matricula,
        "nome": input("Nome: ").strip(),
        "idade": int(input("Idade: ")),
        "curso": input("Curso (sigla): ").strip().upper(),
        "modulo": int(input("Módulo (1 a 8): ")),
        "materia_preferida": input("Matéria preferida: ").strip(),
    }
    turma.append(aluno)
    print(f"[OK] O aluno {aluno['nome']} foi cadastrado.")


def consultar(turma):
    matricula = input("Matrícula para consultar: ").strip()
    aluno = buscar(turma, matricula)
    if aluno is None:
        print(f"[AVISO] A matrícula {matricula} não está cadastrada.")
        return
    print("[OK] Aluno encontrado:")
    mostrar(aluno)


def atualizar(turma):
    matricula = input("Matrícula para atualizar: ").strip()
    aluno = buscar(turma, matricula)
    if aluno is None:
        print(f"[AVISO] A matrícula {matricula} não está cadastrada.")
        return

    print("Digite os novos dados. Para manter um dado como está, aperte Enter.")
    nome = input(f"Nome ({aluno['nome']}): ").strip()
    idade = input(f"Idade ({aluno['idade']}): ").strip()
    curso = input(f"Curso ({aluno['curso']}): ").strip()
    modulo = input(f"Módulo ({aluno['modulo']}): ").strip()
    materia = input(f"Matéria preferida ({aluno['materia_preferida']}): ").strip()

    if nome != "":
        aluno["nome"] = nome
    if idade != "":
        aluno["idade"] = int(idade)
    if curso != "":
        aluno["curso"] = curso.upper()
    if modulo != "":
        aluno["modulo"] = int(modulo)
    if materia != "":
        aluno["materia_preferida"] = materia
    print(f"[OK] Os dados de {aluno['nome']} foram salvos.")


def excluir(turma):
    matricula = input("Matrícula para excluir: ").strip()
    aluno = buscar(turma, matricula)
    if aluno is None:
        print(f"[AVISO] A matrícula {matricula} não está cadastrada.")
        return
    turma.remove(aluno)
    print(f"[OK] O aluno {aluno['nome']} foi excluído.")


def listar(turma):
    if len(turma) == 0:
        print("[AVISO] A turma está vazia.")
        return

    print("Ordenar por: 1 - Nome | 2 - Idade | 3 - Módulo")
    ordem = input("Opção: ").strip()

    # key diz qual dado de cada aluno será comparado na ordenação
    if ordem == "1":
        alunos = sorted(turma, key=lambda aluno: aluno["nome"].lower())
    elif ordem == "2":
        alunos = sorted(turma, key=lambda aluno: aluno["idade"])
    elif ordem == "3":
        alunos = sorted(turma, key=lambda aluno: aluno["modulo"])
    else:
        print("[ERRO] Opção de ordenação inválida.")
        return

    for aluno in alunos:
        mostrar(aluno)
    print(f"[OK] Total de alunos: {len(alunos)}")


def resumir(turma):
    if len(turma) == 0:
        print("[AVISO] A turma está vazia.")
        return

    soma = 0
    mais_novo = turma[0]
    mais_velho = turma[0]
    for aluno in turma:
        soma += aluno["idade"]
        if aluno["idade"] < mais_novo["idade"]:
            mais_novo = aluno
        if aluno["idade"] > mais_velho["idade"]:
            mais_velho = aluno

    print("[OK] Resumo da turma")
    print(f"Média de idade: {soma / len(turma):.1f} anos")
    print(f"Mais novo: {mais_novo['nome']} ({mais_novo['idade']} anos)")
    print(f"Mais velho: {mais_velho['nome']} ({mais_velho['idade']} anos)")

    print("Alunos por módulo:")
    for modulo in range(1, 9):
        quantidade = 0
        for aluno in turma:
            if aluno["modulo"] == modulo:
                quantidade += 1
        print(f"  Módulo {modulo}: {quantidade}")


def menu():
    turma = []

    while True:
        print("\n===== TURMA DE ALUNOS =====")
        print("1 - Cadastrar")
        print("2 - Consultar")
        print("3 - Atualizar")
        print("4 - Excluir")
        print("5 - Listar")
        print("6 - Resumir a turma")
        print("0 - Sair")
        opcao = input("Opção: ").strip()

        if opcao == "1":
            cadastrar(turma)
        elif opcao == "2":
            consultar(turma)
        elif opcao == "3":
            atualizar(turma)
        elif opcao == "4":
            excluir(turma)
        elif opcao == "5":
            listar(turma)
        elif opcao == "6":
            resumir(turma)
        elif opcao == "0":
            print("[OK] Programa encerrado.")
            break
        else:
            print("[ERRO] Opção inválida.")


menu()
