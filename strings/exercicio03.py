# 13. Desenvolva um programa que peça ao usuário para inserir uma frase e, em seguida, imprima esta frase sem espaços em branco no início e no final.

# Mensagens iniciais
nome_usuario = input(f"Para iniciar digite o seu nome: ")
print (f"Seja bem vindo, {nome_usuario}! Siga as instruções abaixo: ")

# a) Solicite ao usuário que digite uma frase
frase = str(input(f"Digite a frase desejada: "))

# b) Eliminar os espaços no início e fim da frase
resultado = frase.strip()

# c) Imprima o resultado
print(f"{resultado}")
