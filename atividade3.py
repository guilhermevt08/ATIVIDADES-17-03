import os
os.system("cls")

def calculae_imc(peso, altura):
    return peso / (altura * altura)

def verificar_situacao(imc):
    if imc >= 40:
        classificacao = "Obesidade Grau III (Mórbida)"
        recomendacao = "Procure um médico urgentemente e faça uma dieta."
    elif imc >= 35:
        classificacao = "Obesidade Grau II"
        recomendacao = "Faça uma dieta e pratique exercícios físicos."
    elif imc >= 30:
        classificacao = "Obesidade Grau I"
        recomendacao = "Procure um médico para avaliação e tratamento."
    elif imc >= 25:
        classificacao = "Sobrepeso"
        recomendacao = "Adote uma dieta equilibrada e pratique exercícios físicos regularmente."
    elif imc >= 18.5:
        classificacao = "Peso Normal"
        recomendacao = "Mantenha um estilo de vida saudável."
    else:
        classificacao = "Abaixo do Peso"
        recomendacao = "Consulte um nutricionista para avaliação e orientação."
    return classificacao, recomendacao

print("= Solicitando dados =")
peso = float(input("Digite o peso (kg): "))
altura = float(input("Digite a altura (m): "))

imc = calculae_imc(peso, altura)
classificacao, recomendacao = verificar_situacao(imc)

print("\n= Exibindo dados =")
print(f"IMC: {imc:.2f}")
print(f"Classificação: {classificacao}")
print(f"Recomendação: {recomendacao}")


