'''Escreva um programa que leia a velocidade de um carro.

Se ele ultrapassar 80Km/h, mostre uma mensagem dizendo que ele foi multado.

A multa vai custar R$7,00 por cada KM acima do limite.'''

velocidade = float(input('Qual a velocidade do carro? '))
if velocidade > 80:
    multa = (velocidade - 80) * 7
    print('Você estava acima da velocidade permitida. O valor da multa para {} Km/h é de R${:.2f}.'.format(velocidade, multa))
else:
    print('Você não estava acima da velocidade permitida. Parabéns!')
print('Tenha um bom dia!')