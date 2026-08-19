"""As Organizações Tabajara resolveram dar um aumento de salário aos seus colaboradores e lhe contrataram para desenvolver o programa que calcula os reajustes. Faça um programa que recebe o salário de um colaborador e o reajuste segundo o seguinte critério, baseado no salário atual:
salários até R$ 2.800,00 (incluindo) : aumento de 20%
salários entre R$ 2.800,00 e R$ 7.000,00 : aumento de 15%
salários entre R$ 7.000,00 e R$ 15.000,00 : aumento de 10%
salários de R$ 15.000,00 em diante : aumento de 5%
Após o aumento ser realizado, informe na tela:

o salário antes do reajuste;
o percentual de aumento aplicado;
o valor do aumento;
o novo salário, após o aumento."""

sColab = float(input("Bem vindo à calculadora de reajuste \nInsira o salário do colaborador em questão: R$"))

if(sColab <=2800.00):
    sColabR = sColab * (20/100) 
    reajuste = sColab + sColabR
    print(f"O salário do colaborador era de {sColab:.2f}, teve um ajuste de 20%, o valor do aumento foi R${sColabR} e com o salario mais o reajuste foi para {reajuste:.2f}")
elif(sColab > 2800.00 and sColab <=7000.00):
    sColabR = sColab * (15/100) + sColab
    reajuste = sColab + sColabR
    print(f"O salário do colaborador era de {sColab:.2f}, teve um ajuste de 20%, o valor do aumento foi R${sColabR} e com o salario mais o reajuste foi para {reajuste:.2f}")
elif(sColab > 7000.00 and sColab <= 15000.00):
    sColabR = sColab * (10/100)
    reajuste = sColab + sColabR
    print(f"O salário do colaborador era de {sColab:.2f}, teve um ajuste de 20%, o valor do aumento foi R${sColabR} e com o salario mais o reajuste foi para {reajuste:.2f}")
elif(sColab > 15000.00):
    sColabR = sColab * (5/100)
    reajuste = sColab + sColabR
    print(f"O salário do colaborador era de {sColab:.2f}, teve um ajuste de 20%, o valor do aumento foi R${sColabR} e com o salario mais o reajuste foi para {reajuste:.2f}")
else:
    print("Erro!")
    
