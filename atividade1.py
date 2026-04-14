import os
from datetime import date

os.system("cls")


def calcular_idade(ano_nascimento):
    ano_atual = date.today().year
    return ano_atual - ano_nascimento

print("= Solicitando dados =")
ano_nascimento = int(input("Digite o ano de nascimento: "))

idade = calcular_idade(ano_nascimento)
print("\n= Exibindo Resultado =")
print(f"idade: {idade} ")
print(f"Você nasceu em: {ano_nascimento} ")
print("Parabéns, você tem " + str(idade) + " anos")
