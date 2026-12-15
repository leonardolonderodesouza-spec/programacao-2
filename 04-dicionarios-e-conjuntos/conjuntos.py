# Exercício 8 - Conjuntos (Set)
# Conjunto não guarda repetidos e não tem ordem: a cada execução,
# os itens podem aparecer em uma sequência diferente.

# Turma de teste
turma = [
    {"nome": "Ana", "curso": "TDS", "materia_preferida": "Programação"},
    {"nome": "Bruno", "curso": "TDS", "materia_preferida": "Matemática"},
    {"nome": "Carla", "curso": "INF", "materia_preferida": "Matemática"},
    {"nome": "Davi", "curso": "INF", "materia_preferida": "Física"},
]

# Set com os cursos: são 4 alunos, mas só 2 cursos diferentes
cursos = set()
for aluno in turma:
    cursos.add(aluno["curso"])
print("Cursos:", cursos)

# Set com as matérias preferidas
materias = set()
for aluno in turma:
    materias.add(aluno["materia_preferida"])
print("Matérias:", materias)

# Tirar uma matéria (o discard não dá erro se ela não existir)
materias.discard("Física")
print("Matérias sem Física:", materias)

# Comparar dois sets: as matérias preferidas de cada curso
materias_tds = set()
materias_inf = set()
for aluno in turma:
    if aluno["curso"] == "TDS":
        materias_tds.add(aluno["materia_preferida"])
    else:
        materias_inf.add(aluno["materia_preferida"])

print("\nMatérias de TDS:", materias_tds)
print("Matérias de INF:", materias_inf)
print("União (em qualquer um dos dois):", materias_tds | materias_inf)
print("Interseção (nos dois):", materias_tds & materias_inf)
print("Diferença (só em TDS):", materias_tds - materias_inf)
