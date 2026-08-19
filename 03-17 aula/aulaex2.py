import math

x = float(input("Digite o valor de x: "))
y = float(input("Digite o valor de y: "))

valor = ((math.sqrt(math.pow(3,math.floor(x +y)))) / (math.cos(y) + (math.pi/x)))
print(valor)

#!--------------------------------
numerador = math.sqrt(math.pow(3,math.floor(x + y)))
denominador = (math.cos(y) + (math.pi/x))

valor2= (numerador / denominador)
print(valor2)
