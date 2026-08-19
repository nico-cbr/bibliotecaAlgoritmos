"""Crie um algoritmo que leia o número do mês (1 a 12) e emita na tela uma mensagem informando o nome do mês e a quantidade de dias que ele possui."""

r = int(input("Insira o  numéro do mês: "))

if(r == 1):
    print("Janeiro - 31 dias")
elif(r==2):
    print("Fevereiro - 28 dias (não bissexto)")
elif(r==3):
    print("Março - 31 dias")
elif(r==4):
    print("Abril - 30 dias")
elif(r==5):
    print("Maio - 31 dias") 
elif(r==6):
    print("Junho - 30 dias")
elif(r==7):
    print("Julho - 31 dias")
elif(r==8):
    print("Agosto - 31 dias")
elif(r==9):
    print("Setembro - 30 dias")
elif(r==10):
    print("Outubro - 31 dias")
elif(r==11):
    print("Novembro - 30 dias")
elif(r==12):
    print("Dezembro - 31 dias")