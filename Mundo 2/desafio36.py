'''Escreva um programa para aprovar o empréstimo bancário para a compra de uma casa.
O programa vai perguntar o valor do imóvel, o salário do comprador e em quantos anos ele vai pagar.

Calcule o valor da prestação mensal, sabendo que ela não pode exceder 30% do salário ou então empréstimo negado.'''

print('*-*' * 30)
print('Bem vindo ao simulador de financiamento')
print('*-*' * 30)

imovel = float(input('Qual o valor do imóvel que você deseja comprar? '))
salario = float(input('Qual o valor do seu salário bruto? '))
parcelas = int(input('Quantos parcelas? Informe em anos. '))
prestacao = imovel / (parcelas * 12)

if prestacao > salario * 30 / 100:
    print('Infelizmente você não poderá financiar este imóvel.')
    print('O valor da sua parcela é de R${:.2f}'.format(prestacao))
    print('O valor da parcela excede 30% do seu salário, que seria de R${:.2f}'.format(salario * 30 / 100))
else:
    print('Parabéns! Você pode financiar este imóvel!')
    print('O valor da sua parcela é de R${:.2f}'.format(prestacao))
print('*---FIM---*')
