# Exercício 8
# Leia uma temperatura e classifique: frio (<15), ameno (15-25), quente (>25).

# escreva seu código abaixo

temperatura = float(input("Digite a temperatura: "))
if temperatura <= 15:
    print("A temperatura e fria!")
elif temperatura >= 15 and temperatura <= 25:
    print("A temperatura e amena!")
else:
    print("A temperatura e quente!")
