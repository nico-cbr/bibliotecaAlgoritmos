# Faça um Programa que pergunte quanto você ganha por hora e o número de horas trabalhadas no mês. Calcule e mostre um relatório com o valor total do seu salário no referido mês (salário bruto), sabendo-se que são descontados 7.5% para o Imposto de Renda, 8% para o INSS e 1% para o sindicato. Faça um programa que nos dê:
# salário bruto.
# quanto pagou de imposto de renda (calcule sobre o salário bruto).
# quanto pagou ao INSS (calcule sobre o salário bruto).
# quanto pagou ao sindicato (calcule sobre o salário bruto).
# o salário líquido (o que sobrou após os descontos).

#  Modelo de relatório:
# + Salário Bruto: R$
# - IR (7.5%): R$
# - INSS (8%): R$
# - Sindicato (1%): R$
# = Salário Líquido: R$


valorHoraT = float(input("Insira o valor da hora trabalhado: "))
qtdHorasT = int(input("Insira quantas horas você trabalha no mês: "))

sBruto = valorHoraT * qtdHorasT

ir = sBruto * (7.5 / 100)
inss = sBruto * (8 / 100)
sindicato = sBruto * (1 / 100)

sLiquido = sBruto - (ir + inss + sindicato)

print(f"""
                Holerite
      + Salário Bruto:    R$ {sBruto}
      - Imposto de renda: R$ {ir:.2f}
      - INSS:             R$ {inss:.2f}
      - Sindicato:        R$ {sindicato:.2f}
      = Salário Líquido:  R$ {sLiquido:.2f}
      """)