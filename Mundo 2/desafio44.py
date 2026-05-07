'''Elabore um programa que calcule o valor a ser pago por um produto, considerando o seu preço normal e condição de pagamento:
- À vista dinheiro/cheque: 10% de desconto;
- À vista no cartão: 5% de desconto;
- Em até 2x no cartão: Preço normal;
- 3x ou mais no cartão: 20% juros.'''

print('*-'*20)
print('Calculadora de descontos')
print('-'*20)

preço = float(input('Qual o preço do produto? R$ '))
print('Informe o método de pagamento:')
print('1 - À vista - Dinheiro/PIX')
print('2 - À vista - Cartão Débito ou Crédito')
print('3 - Parcelado em 2x no Cartão de Crédito')
print('4 - Parcelado em 3x ou mais no Cartão de Crédito')
método = int(input('Qual a forma de pagamento? '))

if método == 1:
    valorfinal = preço - (preço * 10/100)
    print('O método escolhido possuí um desconto de 10%.')
    print('O valor a ser pago com desconto aplicado de 10% é de R${:.2f}'.format(valorfinal))
elif método == 2:
    valorfinal = preço - (preço * 5/100)
    print('O método escolhido possuí um desconto de 5%.')
    print('O valor a ser pago com desconto aplicado de 5% é de R${:.2f}'.format(valorfinal))
elif método == 3:
    valorfinal = preço
    print('O método escolhido não possuí desconto.')
    print('O valor a ser pago é de R${:.2f}'.format(valorfinal))
elif método == 4:
    valorfinal = preço + (preço * 20/100)
    print('O método escolhido possuí juros de 20%.')
    print('O valor a ser pago com juros aplicado de 20% é de R${:.2f}'.format(valorfinal))

print('Obrigado pela sua compra!')
