# 10. Escreva um programa que calcule a área de um círculo, recebendo o raio como entrada.

import math

# Mensagens iniciais
nome_usuario = input(f"Para começar digite o seu nome: ")
print(f"Seja bem vindo, {nome_usuario}")
print(f"Siga as instruções abaixo")

# a) Solicite ao usuário que digite o raio
raio = float(input(f"Digite o valor do raio: "))

# b) Área do círculo
area = math.pi * raio ** 2

# c) Imprima o resultado
print(f"A área do círculo é igual a {area}")