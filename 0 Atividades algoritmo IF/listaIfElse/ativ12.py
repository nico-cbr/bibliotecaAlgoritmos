import random

print("Bem vindo ao Tente pensar como o Computador! ")
x = int(input("Digite um numero: "))
y = int(input("Digite outro numero: "))
ten = int(input(f"digite um numero que esteja entre {x} e {y}: "))

nAleatorio = random.randint(x, y)

if(ten == nAleatorio):
    print(f"Parabéns você acertou! O número era {nAleatorio}")
else:
    print(f"MUITO RUIM KKKK. Você errouu e o número era {nAleatorio}.")
