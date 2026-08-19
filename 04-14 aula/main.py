#Estruturas de repetição {while/for}
senha = input("Digite a senha: ")
cont = 3

while(senha != "1234"):
    print("Erro: Senha Inválida")
    cont = cont - 1
    if(cont == 1):
        print("ATENÇÃO: Ultima tentativa")
    else:
        print("Voce tem", cont,"tentativa(s)")
    
    if(cont <= 0):
        break
    senha = input("Digite a senha novamente: ")

if(cont > 0):
    print("Senha correta: ", senha)
else:
    print("Senha bloqueda por varias tentativas")