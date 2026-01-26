# 21: Conversor de Temperatura

# Mensagens iniciais

nome_usuario = input(f"Para começar digite o seu nome: ")
print(f"Seja bem vindo ao conversor de temperatura, {nome_usuario}")
print(f"Siga as instruções abaixo: ")

try:
# a) Solicite ao usuário que digite a temperatura
    celsius = float(input(f"Digite o valor da temperatura em Celsius: "))

# b) Converta para Fahrenheit.
    fahrenheit = (celsius * 1.8) + 32

# c) Imprima o resultado
    print(f"O valor {celsius}°C é igual a {fahrenheit}°F.")
except ValueError:
    print(f"Verifique o valor digitado: ")
