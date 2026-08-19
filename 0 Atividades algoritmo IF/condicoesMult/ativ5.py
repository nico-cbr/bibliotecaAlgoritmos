"""Construa um programa que mostre menu exatamente como o exemplo abaixo e implemente o código necessário para seu funcionamento:
== Menu de Opções ==

#-1. Gerar um número aleatório entre X e Y

#-2. X é par ou ímpar?

#-3. Valor R$X com Y% de desconto

#-4. Calcular X e Y com o operador informado (+, -, * ou /)

== Opção escolhida:

#! Peça sempre para o usuário informar os valores de X e Y."""

#- --- --- --- --- -#

import random

while True:
    op = int(input("Insira uma opção:\n1. Gerar um número aleatório entre x e y\n2. Verificar x é par ou impar\n3. Valor de R$x com y% de desconto\n4. Calcular x e y com operador da sua escolha\n5. Sair\n"))
    
    if(op==1):
        x = int(input("x = "))
        y = int(input("y = "))
        r = random.randint(x, y)
        
        print(f"O numero aleatorio entre {x} e {y} foi {r} ")
    elif(op==2):
        x = int(input("x = "))
        r = x % 2
        if(r == 0):
            print(f"{x} é par")
        else: 
            print(f"{x} é impar")
    elif(op==3):
        x = int(input("x = "))
        y = int(input("y = "))
        r = x - (x * (y/100))
        print(f"O valor de R${x} com {y}% igual a {r}")     
    elif(op==4):
        x = int(input("x = "))
        y = int(input("y = "))
        op2 = int(input(f"{x} e {y}\n1. Adição (+)\n2. Subtração (-)\n3. Multiplicação (*)\n4. Divisão (/)"))
        if(op2==1):
            re=x+y
            print(re)
        elif(op2==2):
            re=x-y
            print(re)
        elif(op2==3):
            re=x*y
            print(re)
        elif(op2==4):
            re=x/y
            print(re)
        else:
            print("Erro.")
    elif(op==5):
        print("Saindo...") 
        break
    else:
        print("Erro!")
        
    