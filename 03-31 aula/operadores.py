
"""
* Operadores Relacionais #? ==(igual a), !=(diferente de), >(maior que), >=(maior ou igual que), <(menor que), <=(menor ou igual que).
* Operadores Lógicos #? and(e), or(ou), not(não). Eles funcionam como a tabela verdade, ela é essencial para entender estes operadores
* Operadores Aritméticos #? +, -, *, /, **, //
* Operadores atribuição #? =

* Atividade de login semana passada

- ---

todo: Implemente ao usuario um algoritmo que sokicite ao usuário por um número inteiro.
todo: Em seguida, apresente uma mensagem na tela, indicando se este numero informado está ou não entre 1 e 10:
* 1<= x <= 10
"""
x = int(input("insira um número inteiro: "))

#! Toda operação é por dois valores e não três, três podem funcionar mas só em python
if(1<=x and x<=10): #! se fizer na prova if(1<=x<=10): tira D
    print(f"O número digitado está entre 1 e 10!")
else: 
    print(f"O número não esta entre 1 e 10.")


