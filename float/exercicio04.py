# 9. Faça um programa que converta a temperatura de Celsius para Fahrenheit.

# Mensagens iniciais
nome_usuario = input(f"Para começar digite o seu nome:")
print(f"Seja bem vindo ao conversor de temperatura, {nome_usuario}")
print(f"Siga as instruções abaixo")

# a) Solicite ao usuário que digite a temperatura
valor = float(input(f"Digite o valor da temperatura em Celsius:"))

# b) Converta para Fahrenheit.
fahrenheit = (valor * 1.8) + 32

# c) Imprima o resultado
print(f"O valor {valor}°C é igual a {fahrenheit}°F.")