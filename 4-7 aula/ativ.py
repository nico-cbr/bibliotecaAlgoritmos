salario = float(input("Digite o seu salário: "))

if(salario <= 2428.80):
    print("Isento de alicota.")
elif(salario >= 2428.81 and salario <= 2826.65):
    print("Você tem que pagar 7,5% de alicota")
elif(salario >= 2826.66 and salario <= 3751.05):
    print("Você tem que pagar 15% de alicota")
elif(salario >= 3751.06 and salario <= 4664.68):
    print("Você paga 22,5% de alicota")
elif(salario > 4664.68 ):
    print("Você tem que pagar 27,5% de alicota") 