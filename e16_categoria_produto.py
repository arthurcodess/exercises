# Exercício 16
# Leia o preço e classifique: barato(<50), médio(<100), caro.

# escreva seu código abaixo

preco = float(input("Digite o preco do produto: "))
if preco < 50:
    print("O produto e barato.")
elif preco < 100:
    print("O produto tem o preco medio.")
else:
    print("O produto e caro.")
