dias = int(input('Quantos dias você alugou o carro? '))
km = float(input('Quantos km rodados? '))

valor = (dias * 60) + (km * 0.15)

print('O valor total a ser pago pelos {} dias alugados e {}km rodados é de R${}.'.format(dias, km, valor))