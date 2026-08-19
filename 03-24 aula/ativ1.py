num = int(input("Digite um número: "))

# num é multiplo de 3?

resto = num % 3

if( resto == 0 ):
    print(f"{num} é multiplo de 3")
else:
    print(f"{num} NÃO é multiplo de 3")
    
if( num % 4 == 0):
    print(f"{num} é multiplo de 4")
