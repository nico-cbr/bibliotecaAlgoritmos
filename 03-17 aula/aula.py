# a
#* obter as funções adicionais da biblioteca
#* no inicio do programa (orimeiras linhas)
#* import nome_da_biblioteca

import math

# #raiz quadradada de 9
# raiz = 9 ** (1/2)
# raizBiblioteca = math.sqrt(9)

# print(raiz, raizBiblioteca)

# pot = 3 ** 3
# potB = math.pow(3,3)

# print(pot, potB)

num = float(input("Insira um número não inteiro: "))

numAB = math.floor(num)
numPC = math.ceil(num)
numN = round(num)

print(f"""
      O seu número foi {num}
      Este número arredondado para baixo é igual a: {numAB}
      Este número arredondado para cima é igual a: {numPC}
      Este número arredondado conforme as regras padrões da matemática é igual a: {numN}
      """)