# Exercício 9
# Leia a idade e classifique: criança (<12), adolescente (<18), adulto.

# escreva seu código abaixo

idade = int(input("Digite a idade: "))
if idade < 12:
    print("A pessoa e uma crianca!")
elif idade >= 12 and idade < 18:
    print("A pessoa e um adolescente!")
else:
    print("A pessoa e um adulto!")
    