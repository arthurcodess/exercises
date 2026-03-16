# Exercício 14
# Leia um número e mostre seu valor absoluto.

# escreva seu código abaixo

n = float(input("Digite um numero: "))
if n < 0:
    n = -n
    print(f"O valor absoluto do numero e: {n}")
else:
    print(f"O valor absoluto do numero e: {n}")