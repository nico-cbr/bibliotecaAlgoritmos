# Exercício 1: Visualizador de Telemetria Industrial
# Contexto: Um engenheiro de automação precisa monitorar em tempo real os sinais coletados de sensores industriais e exibidos em um terminal de manutenção.
# Enunciado: Desenvolva um procedimento chamado imprimir_vetor(vetor: list[int]) -> None. Esse procedimento deve receber uma lista de números inteiros representando as leituras e realizar a impressão sequencial de todos os elementos na tela, um por linha.

def imprimir_vetor(vetor: list[int]):
    print(vetor[0])
    print(vetor[1])
    print(vetor[2])
    print(vetor[3])
    print(vetor[4])
    

vet = [0]*5

vet[0] = input(f"Digite o 1º sinal: ")
vet[1] = input(f"Digite o 2º sinal: ")
vet[2] = input(f"Digite o 3º sinal: ")
vet[3] = input(f"Digite o 4º sinal: ")
vet[4] = input(f"Digite o 5º sinal: ")

print(imprimir_vetor(vet))