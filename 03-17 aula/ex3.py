"""
Sortear três numeros aleatorios e mostrar na tela a soma dos dois primeiros e a raiz quadrada da tangente do terceiro
"""


import random
import math

x = random.randint(1,500)
y = random.randint(1,500)
z = random.randint(1,500)

conta1 = (x+y) 
conta2 = math.sqrt(math.fabs(math.tan(z)))

print(conta1, conta2)