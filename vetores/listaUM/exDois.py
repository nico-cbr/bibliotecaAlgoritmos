# Exercício 2: Controle de Estoque de Produtos
# Contexto: Uma loja de eletrônicos possui um sistema de controle de estoque onde cada produto tem um código, uma quantidade em estoque e um preço unitário. O gerente quer saber o valor total em estoque para cada produto.
# Enunciado: Crie uma função calcular_valor_estoque(codigos, quantidades, precos) que recebe três listas:
# codigos: uma lista com os códigos dos produtos.
# quantidades: uma lista com as quantidades em estoque para cada produto.
# precos: uma lista com os preços unitários de cada produto.
# A função deve retornar uma lista com o valor total em estoque para cada produto (quantidade * preço unitário).
# Exemplo de uso:
# codigos = ["A001", "A002", "A003"]
# quantidades = [10, 5, 8]
# precos = [200.0, 150.0, 120.0]
# print(calcular_valor_estoque(codigos, quantidades, precos))
# # Saída esperada: [2000.0, 750.0, 960.0]

def calcularve(quant: list, precos:list):
    valortotal = [0] * 3
    for i in range(0, len(valortotal)):
        valortotal[i] = quant[i] * precos[i]
    
    return valortotal

codigos = ["A001", "A002", "A003"]
quant = [10, 5, 8]
precos = [200.0, 150.0, 120.0]

print(calcularve(quant, precos))