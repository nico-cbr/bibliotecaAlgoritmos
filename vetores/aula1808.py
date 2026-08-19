#para criar um vetor com apenas o tamanho especifico fazemos uma funão que verifica quantos abaixo da média, aqui vamos apenas contar
def verificar_quant_abaixo_media(notas: list) -> list:
    quant = 0 #inicia o contador
    for i in range(0, len(notas)):
        if(notas[i] < media):
            quant += 1 #sempre que entra no if, ou seja esta abaixo, ele incrementa mais um ao contador
    aux = [""] * quant #no final quando sair do for ele cria uma lista vazia com o tamanho especifico da quantidade que esta abaixo da media
    return aux #retorna a lista

#agora aqui é pra realmente preencher essa lista
def abaixo_media(notas: list[int], nomes: list[str], aux: list) -> list:
    j = 0 #pra nao estourar o tamanho da lista que fizemos usamos um contador aparte do for abaixo
    for i in range(0, len(notas)):
        if(notas[i] < media): #verifica quem ta abaixo da media
            aux[j] = nomes[i] #associa o indice j ao nome que esta abaixo da média
            j += 1 #incrementa para nao perder aquilo que esta no indice (so incrementa quando o aux é preenchido )
    return aux #dei um return vai que no seu programa vc precisa dessa lista kk

alunos = ["A", "B", "C","D", "F", "G"] # inicia as variaveis padrão do Exercicio
notas = [75,80,90,50,66,89]
media = 75
print(abaixo_media(notas, alunos, verificar_quant_abaixo_media(notas))) #chama as funções