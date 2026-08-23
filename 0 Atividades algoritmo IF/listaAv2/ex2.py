def buscar_contagem(lista: list, valor: int) -> list:
    cont = 0
    aux = [0] * 2
    for i in range(0, len(lista)):
        if(lista[i] == valor):
            aux[0] = i
            cont += 1
            break
        else:
            cont += 1
    aux[1] = cont
    return aux

lista = [8, 3, 15, 22, 4, 9]
valor = 4

print(buscar_contagem(lista,valor))