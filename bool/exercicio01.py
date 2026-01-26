# 16. Escreva um programa que avalie duas expressões booleanas inseridas pelo usuário e retorne o resultado da operação AND entre elas.

# Mensagens iniciais
nome_usuario = input(f"Para iniciar digite o seu nome: ")
print(f"Seja bem vindo, {nome_usuario}! Siga as instruções abaixo: ")

# a) Solicite ao usuário que digite a expressão um
expressao01 = eval(input(f"Digite a expressão número 1: "))

# b) Solicite ao usuário que digite a expressão dois
expressao02 = eval(input(f"Digite a expressão número 2: "))

# c) Avalie as expressões e retorne o resultado

resultado = expressao01 and expressao02

# d) Imprima o resultado
print (f"{resultado}")
