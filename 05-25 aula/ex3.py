sNotas = 0
qtd = 5
for i in range(1, qtd+1):
    notas = int(input(f"Insira a nota do aluno {i}: "))
    sNotas += notas
media = sNotas / qtd 
print(f"A soma das notas foi {sNotas} e a média {media}")