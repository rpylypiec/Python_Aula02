# 22: Verificador de Palíndromo

# Mensagens iniciais
nome_usuario = input("Para iniciar digite o seu nome: ")
print(f"Seja bem vindo ao verificador de palíndromo, {nome_usuario}")
print("Siga as instruções abaixo: ")

entrada = input("Digite uma palavra ou frase: ")
if isinstance(entrada, str):
    formatado = entrada.replace(" ", "").lower()
    if formatado == formatado[::-1]:
        print("É um palíndromo.")
    else:
        print("Não é um palíndromo.")
else:
    print("Entrada inválida, digite uma palavra ou frase")
