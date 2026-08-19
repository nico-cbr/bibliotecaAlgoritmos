# Exercício 4: Gestão de Salários de Funcionários
# Contexto: Uma empresa quer saber qual é o salário médio dos seus funcionários e identificar os funcionários que ganham acima da média.
# Enunciado: Crie uma função salarios_acima_media(salarios, nomes) que recebe duas listas:
# salarios: uma lista com os salários dos funcionários.
# nomes: uma lista com os nomes dos funcionários.
# A função deve calcular a média dos salários e retornar uma lista com os nomes dos funcionários que ganham acima da média.
# Exemplo de uso:
# salarios = [3000, 2500, 5000, 4000, 3200]
# nomes = ["Carlos", "Maria", "Pedro", "Ana", "Luiza"]
# print(salarios_acima_media(salarios, nomes))
# Saída esperada: ['Carlos', 'Pedro', 'Ana']

def salariosMedia(salarios: list, nomes: list):
    aux = [''] * len(salarios)
    media = 0
    soma = 0
    
    for j in range(0, len(salarios)):
        soma = (soma + salarios[j])
        
    media = soma / (len(salarios))
    
    for i in range(0, len(salarios)):
        if(salarios[i] >= media):
            aux[i] = nomes[i]
    print(aux)
    
nomes = ["Carlos", "Maria", "Pedro", "Ana", "Luiza"]
salarios = [3000, 2500, 5000, 4000, 3200]

salariosMedia(salarios, nomes)