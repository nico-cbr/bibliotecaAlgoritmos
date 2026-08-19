# Um cliente quer colocar piso em uma sala quadrada.
# O programa deve:
# Receber o valor do lado.
# Calcular:
# Área
# Perímetro
# Exibir ambos os resultados ao usuário.


lado = float(input("Qual o tamanho de um lado da sala? "))
area = lado ** 2
perimetro = lado * 4

print(f"A area da sala é {area:.2f} e se perimetro {perimetro:.2f}")