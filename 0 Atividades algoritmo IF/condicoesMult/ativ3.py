"""
As Organizações Tabajara resolveram dar um aumento de salário aos seus colaboradores e o contrataram para desenvolver o programa que vai calcular os reajustes. Faça um programa que recebe o salário de um colaborador e calcule o reajuste segundo o seguinte critério baseado no salário atual:
até R$ 710,00 (incluindo): aumento de 20%
entre R$ 710,00 e R$ 1.000,00: aumento de 15%
entre R$ 1.000,00 e R$ 2.500,00: aumento de 10%
de R$ 2.500,00 em diante: aumento de 5%
Após o aumento ser realizado, informe na tela:

- salário antes do reajuste;

- percentual de aumento aplicado;

- valor do aumento;

- novo salário, após o aumento.
"""
sColab = float(input("Bem vindo à calculadora de reajuste \nInsira o salário do colaborador em questão: R$"))

if(sColab <=710):
    reajuste = sColab * (20/100) + sColab
    print(f"O salário do colaborador era de {sColab:.2f} e com reajuste foi para {reajuste:.2f}")
elif(sColab > 710 and sColab <=1000):
    reajuste = sColab * (15/100) + sColab
    print(f"O salário do colaborador era de {sColab:.2f} e com reajuste foi para {reajuste:.2f}")
elif(sColab > 1000 and sColab <= 2500):
    reajuste = sColab * (10/100) + sColab
    print(f"O salário do colaborador era de {sColab:.2f} e com reajuste foi para {reajuste:.2f}")
elif(sColab > 2500):
    reajuste = sColab * (5/100) + sColab
    print(f"O salário do colaborador era de {sColab:.2f} e com reajuste foi para {reajuste:.2f}")
else:
    print("Erro!")