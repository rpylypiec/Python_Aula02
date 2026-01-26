# 20. Escreva um programa que verifique se dois números fornecidos pelo usuário são diferentes.

# Mensagens iniciais
nome_usuario = input(f"Para iniciar digite o seu nome: ")
print(f"Seja bem vindo, {nome_usuario}! Siga as instruções abaixo: ")

# a) Solicite ao usuário que digite a expressão um
numero01 = eval(input(f"Digite o número 1: "))

# b) Solicite ao usuário que digite a expressão dois
numero02 = eval(input(f"Digite o número 2: "))

# c) Avalie as expressões e retorne o resultado

resultado = numero01 != numero02

# d) Imprima o resultado
print (f"{resultado}")