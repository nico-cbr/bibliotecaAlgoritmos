# Um engenheiro precisa calcular a área de um terreno circular.
# O programa deve:
# Receber o valor do raio.
# Utilizar π = 3.14159.
# Calcular e mostrar a área do círculo.
# Fórmula:
#  Área = π × raio²

raio = float(input("Insira o valor do raio: "))
pi = 3.14159
area = pi * (raio ** 2)

print(f"O valor da area do circulo é {area:.2f}")