# 25: Conversão de Tipo com Validação

# Mensagens iniciais
nome_usuario = input("Para iniciar digite o seu nome: ")
print(f"Seja bem vindo ao classificador de números, {nome_usuario}")
print("Siga as instruções abaixo: ")


# a) Solicite ao usuário que uma lista de números
entrada_lista = input("Digite uma lista de números separada por vírgula: ")

# b) Conversão da lista de string para inteiros
numeros_str = entrada_lista.split(",")
numeros_int = []

# c) Try Except
try:
    for num in numeros_str:
        numeros_int.append(int(num.strip()))
    print("Lista inteiros: ", numeros_int)
except ValueError:
    print("Erro, verifique se todos os números são inteiros.")