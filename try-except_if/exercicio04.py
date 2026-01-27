# 24: Classificador de Números

# Mensagens iniciais
nome_usuario = input("Para iniciar digite o seu nome: ")
print(f"Seja bem vindo ao classificador de números, {nome_usuario}")
print("Siga as instruções abaixo: ")

try:
    # a) Solicite ao usuário que digite um número
    numero = int(input("Digite um número: "))

    # b) Condicionais para classificar o número
    if numero > 0:
        print("Positivo")
    elif numero < 0:
        print("Negativo")
    else:
        print("Zero")
    if numero % 2 == 0:
        print("Par")
    else:
        print("Ímpar")
except ValueError:
    print("Por favor, digite um número inteiro válido.")