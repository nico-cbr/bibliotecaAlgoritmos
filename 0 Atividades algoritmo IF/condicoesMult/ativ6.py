"""
Faça um programa que faça 5 perguntas para uma pessoa sobre um crime. As perguntas são:
*Telefonou para a vítima?
*Esteve no local do crime?
*Mora perto da vítima?
*Devia para a vítima?
*Já trabalhou com a vítima?
O programa deve no final emitir uma classificação sobre a participação da pessoa no crime. Se a pessoa responder positivamente a 2 questões ela deve ser classificada como "Suspeita", entre 3 e 4 como "Cúmplice" e 5 como "Assassino". Caso contrário, ele será classificado como "Inocente".
"""

print("Ateção, faremos 5 perguntas para voce sobre um crime que aconteceu, responda sinceramente\n")

r1 = int(input("Você telefonou para a vítima?\n0. Sim\n1. Não\nResposta: "))
r2 = int(input("Você esteve no local do crime?\n0. Sim\n1. Não\nResposta: "))
r3 = int(input("Você mora perto da vítima?\n0. Sim\n1. Não\nResposta: "))
r4 = int(input("Você devia para vítima?\n0. Sim\n1. Não\nResposta: "))
r5 = int(input("Você ja trabalhou com a vítima?\n0. Sim\n1. Não\nResposta: "))

re = r1+r2+r3+r4+r5

if(re<2):
    print("Você é inocente")
elif(re==2):
    print("Você é um suspeito")
elif(re==3 or re==4):
    print("Você é um cumplice")
elif(re==5):
    print("Você está preso!")
