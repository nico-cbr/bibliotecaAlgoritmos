# Exercício 1: Análise de Notas de Estudantes
# Contexto: Uma escola quer calcular a média das notas dos alunos de uma turma e identificar se algum aluno obteve uma nota abaixo da média. Crie uma função que calcule a média das notas de todos os alunos e, em seguida, retorne uma lista com o nome dos alunos cujas notas estão abaixo da média.
# Enunciado: Crie uma função verificar_notas_abaixo_da_media(notas, nomes) que recebe duas listas:
# notas: uma lista com as notas dos alunos.
# nomes: uma lista com os nomes dos alunos.
# A função deve calcular a média das notas e retornar uma lista com os nomes dos alunos cujas notas estão abaixo da média.
# Exemplo de uso:
# notas = [7, 4, 9, 6, 5]
# nomes = ["João", "Maria", "Pedro", "Ana", "Lucas"]
# print(verificar_notas_abaixo_da_media(notas, nomes))
# # Saída esperada: ['Maria', 'Ana', 'Lucas']


def verificar_notas(notas: list[int], nomes: list[str]) -> list:
    aux = [''] * len(notas)
    for i in range(0, len(notas)):
        if(notas[i] <= 6):
            aux[i] = nomes[i]
    print(aux)

notas = [7, 4, 9, 6, 5]
nomes = ["João", "Maria", "Pedro", "Ana", "Lucas"]

print(verificar_notas(notas, nomes))