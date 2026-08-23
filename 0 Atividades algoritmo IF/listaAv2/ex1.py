def buscar_produtos(codigos: list, codigo_buscado: str) -> None:
    for i in range(0, len(codigos)):
        if codigos[i] == codigo_buscado:
            print(codigos[i])
            break

codigos = ["B12", "A45", "C78", "D33", "A45"]
codigo_buscado = "D33"

buscar_produtos(codigos, codigo_buscado)