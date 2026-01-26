# 14. Faça um programa que peça ao usuário para digitar uma data no formato "dd/mm/aaaa" e, em seguida, imprima o dia, o mês e o ano separadamente.

# Mensagens iniciais
nome_usuario = input(f"Para iniciar digite o seu nome: ")
print(f"Seja bem vindo, {nome_usuario}! Siga as instruções abaixo: ")

# a) Solicite ao usuário que digite uma data no formato dd/mm/aaaa
data = input(f"Digite a data desejada: ")

# b) Separar o dia, mês e ano por /
dia, mes, ano = data.split('/')

# c) Imprima o resultado
print(f"O dia é {dia}, do mês de {mes} do ano de {ano}")