"""
Crie um algoritmo que receba o valor de x, calcule e imprima o valor de f(x):

      { 1, se x ≤ 1
f(x) ={ 2, se 1 < x ≤ 2
      { x², se 2 < x ≤ 3
      { x³, se x > 3
"""

x = float(input("Insira um valor para x: "))

if(x <= 1):
    fx=1
elif(1 < x and x <= 2):
    fx=2
elif(2<x and x <=3):
    fx=x**2
elif(x>3):
    fx=x**3
else:
    print("Erro!")
    
print(f"O valor de F(x) é igual a {fx:.2f}")
