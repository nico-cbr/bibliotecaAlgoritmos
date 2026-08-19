"""
Solicite para o usuario seu login de acesso ao nosso programa. Caso o usuario tenha informado "aula" saida TRUE, caso contrario FALSE
"""

print("Seja bem vindo a nossa plataforma, digite o seu login e senha para acessar:")
login = input("Login: ")
senha = input("Senha: ")

# cont = 0

# if(login == "aula"):
#     cont = cont + 1
# if(senha == "1234"):
#     cont = cont + 1
# if(cont == 2):
#     print("Acesso liberado.")
# else:
#     print("Acesso negado.")

# --- pular

# loginsenha = login + senha
# if(loginsenha == "aula1234"):
#     print("Acesso liberado.")
# else:
#     print("Acesso negado.")
    


if(login == "aula"):
    if(senha == "1234"):
        print("Você está liberado pra assistir a aula, carregando...")
    else:
        print("Acesso negado.")
else:
    print("Acesso negado.")
