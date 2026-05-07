real = float(input('Quantos reais você possui: R$'))

dolar = real / 3.27
euro = real / 3.5
iene = real / 2.9

print('Você pode comprar US${:.2f} dólares, EURO${:.2f} e YE${:.2f} com R${:.2f} reais'.format(dolar, euro, iene, real))