import os

media_final=0

Soma_das_Notas=0

os.system("cls")

for i in range (1,4):
    
    Notas=float(input("Digite a Sua nota "))
    
    Soma_das_Notas+=Notas
    
media_final= Soma_das_Notas /3

print(f"A média é de {media_final}")

if media_final >= 7.0 :
    print(" Aprovado ")
    
elif media_final < 4.0 :
    print(" Reprovado ")
    
else:
    
    print(" Recuperação ")
    