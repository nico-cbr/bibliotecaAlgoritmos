# Dada a equação: ax2+bx+c=0
# peça para o usuário informar o valor de a, b e c e calcule:
# x1=−b+b2−4ac2a     x2=−b−b2−4ac2a
# Para testar seu programa e não obter valores “fora do normal”, utilize como entrada:
# a = 1, b = -1, c = -6 → Delta é 25, x = 3 e -2
# a = 1, b = -8, c = 16 → Delta é 0, x = 4 e 4
# a = 1, b = -3, c = 54 → Delta é 225, x = 9 e –6

print("Bem vindo a calculadora de Bhaskara")
a = int(input("Informe o valor de a: "))
b = int(input("Informe o valor de b: "))
c = int(input("Informe o valor de c: "))

delta = (b**2) - 4 * a * c
x1 = (-b+((delta)** (1/2))) / 2 * a
x2 = (-b-((delta)** (1/2))) / 2 * a

print(f"""
      Dado os valores {a},{b} e {c}
      O valor de delta é {delta} e x1 é {x1} e x2 {x2}
      """)
