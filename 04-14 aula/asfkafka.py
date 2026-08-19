num = 1
soma = 0
contador = 0
maior = 0
impar = 0

while(num != 0):
   num = int(input("Digite um número: (0 para sair)"))

   if(num > maior):
      maior = num
   if((num % 2) != 0):
      impar += 1
   soma = soma + num
   contador += 1

media = soma / (contador - 1)
print(f"A soma de todos os valores é igual a: {soma}, a média é igual a: {media}, o maior valor informado foi: {maior}, e a quantidade de números impares informados foi: {impar}")
