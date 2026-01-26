# 12. Crie um programa que receba o nome completo do usuário e imprima o nome com todas as letras minúsculas.

# Mensagens iniciais
print(f"Seja bem vindo! Para iniciar digite o seu nome completo abaixo")

# a) Solicite ao usuário que digite o nome completo
nome_completo = str(input(f"Digite o seu nome completo: "))

# b) Converta para letras minúsculas
conversor = nome_completo.lower()

# c) Imprima o resultado
print(f"{conversor}")