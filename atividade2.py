import os
os.system("cls")

def media_aritmetica(armazena_nota, quantidade_notas):
    media = sum(armazena_nota) / quantidade_notas
    return media


armazena_nota = []
quantidade_notas = 2

for i in range(quantidade_notas):
    os.system("cls")

    print("= Solicitando dados =")
    while True:
        nota = float(input(f"Digite a nota {i + 1}: "))
        if nota < 0 or nota > 10:
            print("\nA nota deve ser entre 0 e 10. Tente novamente.\n")
        else:
            armazena_nota.append(nota)
            break

os.system("cls")
print("\n= Exibindo dados =")
for i in range(quantidade_notas):
    print(f"Nota {i + 1}: {armazena_nota[i]} ")
print("\nMédia: ", media_aritmetica(armazena_nota, quantidade_notas))