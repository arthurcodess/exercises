# Exercício 15
# Leia um ano e informe se é bissexto.

# escreva seu código abaixo

ano = int(input("Digite um ano: "))
if (ano % 4 == 0 and ano % 100 != 0) or (ano % 400 == 0):
    print(f"O ano {ano} e bissexto.")
else:
    print(f"O ano {ano} nao e bissexto.")