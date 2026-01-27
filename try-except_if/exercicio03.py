# 23: Calculadora Simples

# Mensagens iniciais

nome_usuario = input(f"Para iniciar digite o seu nome: ")
print(f"Seja bem vindo a Calculadora, {nome_usuario}")
print("Realize a sua operação abaixo: ")

try:
# a) Solicite ao usuário que digite o primeiro valor
    valor01 = float(input("Digite o primeiro número: "))

# b) Solicite ao usuário que digite o segundo valor
    valor02 = float(input("Digite o segundo número: "))

# c) Crie o campo de operador
    operador = input("Digite o operador (+, -, *, /): ")

# d) Condicionais de acordo com o operador
    if operador == '+':
        resultado = valor01 + valor02
    elif operador == '-':
        resultado = valor01 - valor02
    elif operador == '*':
        resultado = valor01 * valor02
    elif operador == '/' and valor02 != 0:
        resultado = valor01 / valor02
    else:
        print("Operador inválido ou divisão por zero")
    print("Resultado: ", resultado)
except ValueError:
    print("Erro: Entrada inválida. Certifique-se de inserir números.")