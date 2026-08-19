salario = int(input("Digite o seu salário (desconsidere os centavos): "))

sMinimo = salario / 1614

if(sMinimo == 0):
    print("Seu salário é UM salário minimo.")
else:
    print(f"O seu salário é {round(sMinimo)} veze(s) o salário minimo")