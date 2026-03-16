# Exercício 7
# Leia o valor de uma compra. Se for maior que 100, aplique 10% de desconto.

# escreva seu código abaixo

valor = float(input("Digite o valor da compra: "))
if valor > 100:
    desconto = valor * 0.10
    valor_com_desconto = valor - desconto
    print("O valor da compra com desconto e: ", valor_com_desconto)
else:
    print("O valor da compra e: ", valor)
    