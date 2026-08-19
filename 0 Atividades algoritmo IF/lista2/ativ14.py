#Faça um programa para uma loja de tintas. O programa deverá pedir o tamanho em metros quadrados da área a ser pintada. Considere que a cobertura da tinta é de 1 litro para cada 6 metros quadrados e que a tinta é vendida em latas de 18 litros, que custam R$450,00. O programa deve informar ao usuário a quantidade de latas de tinta a serem compradas e o preço total.


areaCliente = int(input("Informe a area a ser pintada em metros quadrados: (apenas números) "))
litros = areaCliente / 6
latas = round((litros / 18) + 0.5)

precoTotal = latas * 450

print(f"Para pintar {areaCliente} metros quadrados é necessário {litros:.2f} litros, portanto você deverá comprar {latas} lata(s)")