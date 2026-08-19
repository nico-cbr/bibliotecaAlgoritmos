"""
* Construa um programa que mostre menu exatamente como o exemplo abaixo e implemente o código necessário para seu funcionamento:
*        == Menu de Opções ==

 *       1. Somar X e Y

*        2. Potência Y de um número X (xy) (não da pra colocar xy no terminal)
*3. Raiz quadrada de X

*4. Gerar um número aleatório

*== Opção escolhida:

!Para cada opção, peça para o usuário digitar os valores necessários, efetue os cálculos e apresente o resultado na tela.
"""


import random

print("Seja bem vindo ao nosso programinha! \nA seguir escolha dois números e prossiga para ver as opções.")
x = int(input("Digite o valor de x: "))
y = int(input("Digite o valor de y: "))

op = int(input(f"Escolha uma opção: \n1 - Somar3 {x} e {y} \n2 - Potência de {y} de um número {x} \n3 - Raiz quadrada de {x} e {y} \n4 -  Gerar um número aleátorio \n"))

if(op == 1):
    resultado = x + y
    print(f"A soma de {x} e {y} é igual a {resultado}")
elif(op == 2):
    resultado = x**y
    print(f"A potencia de {x} com expoente {y} é igual a {resultado}")
elif(op == 3):
    resultado1 = x**(1/2)
    resultado2 = y**(1/2)
    print(f"A raiz quadrada de {x} e {y} é, respectivamente, igual a {resultado1:.2f} e {resultado2:.2f}")
elif(op == 4):
    resultado = random.randint(x,y)
    print(f"O numero aleatório gerado entre {x} e {y} foi {resultado}")
else:
    print("Opção invalida! Tente novamente")