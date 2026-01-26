# 11. Escreva um programa que receba uma string do usuário e a converta para maiúsculas.

# Mensagens iniciais
nome_usuario = str(input(f"Para iniciar digite o seu nome: "))
print(f"Seja bem vindo, {nome_usuario}")

# a) Solicite ao usuário que digite o texto desejado
texto = str(input(f"Digite o texto desejado: "))

# b) Converta o texto para maiúsculas
conversor = texto.upper()

# c) Imprima o resultado
print(f"{conversor}")