# Exercício 3: Análise de Temperaturas em Diferentes Cidades
# Contexto: Uma estação meteorológica registra as temperaturas médias diárias de diferentes cidades. O analista quer saber quantos dias a temperatura foi superior a uma certa referência em cada cidade.
# Enunciado: Crie uma função dias_acima_referencia(temperaturas, referencia) que recebe duas listas:
# temperaturas: uma lista com as temperaturas médias diárias de uma cidade durante uma semana (7 dias).
# referencia: um número que representa a temperatura de referência.
# A função deve retornar o número de dias em que a temperatura foi superior à referência.
# Exemplo de uso:
# temperaturas = [30, 32, 35, 28, 33, 31, 30]
# referencia = 31
# print(dias_acima_referencia(temperaturas, referencia))
# # Saída esperada: 4


def verificar_temp(temperatura: list, referencia: int):
    quant = 0
    for i in range(0, len(temperatura)):
        if(temperatura[i] >= referencia):
            quant += 1
    print(f"A quantidade de cidades acima da temperatura de referencia é: {quant}")

temperaturas = [30, 32, 35, 28, 33, 31, 30]
referencia = 31

verificar_temp(temperaturas,referencia)