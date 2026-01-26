# 18. Desenvolva um programa que peça ao usuário para inserir um valor booleano e, em seguida, inverta esse valor.

# Mensagens iniciais
nome_usuario = input(f"Para iniciar digite o seu nome: ")
print(f"Seja bem vindo, {nome_usuario}! Siga as instruções abaixo: ")

# a) Solicite ao usuário que digite a expressão um
expressao01 = eval(input(f"Digite a expressão número 1: "))

# c) Avalie as expressões e retorne o resultado

resultado = not expressao01

# d) Imprima o resultado
print (f"{resultado}")
