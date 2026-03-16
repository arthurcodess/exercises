# Exercício 13
# Leia uma letra e informe se é vogal ou consoante.

# escreva seu código abaixo

letra = input("Digite uma letra: ")
if letra in 'aeiouAEIOU':
    print("A letra e uma vogal.")
else:
    print("A letra e uma consoante.")