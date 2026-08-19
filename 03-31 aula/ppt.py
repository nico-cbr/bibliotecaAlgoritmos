import random

j = int(input("Escolha 1-pedra 2-papel 3-tesoura: "))

op = random.randint(1,3)

print(j, op)
if(j < 1 or j > 3):
    print("erro")
elif(j == op):
    print("Vocês empataram")
elif(j == 1 and op == 2 or j == 2 and op == 3 or j == 3 and op == 1):
    print("VOce perdeu.")
elif(j == 3 and op == 2 or j == 1 and op == 3 or j == 2 and op == 1):
    print("voce ganhou")