def buscar_isbn(isbns: list, valor:int) -> None:
    cont = 0
    j = 0
    for i in range(0, len(isbns)):
        if(isbns[i] == valor):
            cont += 1
    aux = [""] * cont
    for i in range(0, len(isbns)):
        if(isbns[i] == valor):
            aux[j] = i
            j += 1
    print(aux)
    
isbns = ["001", "045", "001", "099", "001", "020"]
valor = "001"

buscar_isbn(isbns, valor)