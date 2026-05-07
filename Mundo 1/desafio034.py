'''Escreva um programa que pergunte o salário de um funcionário e calcule o valor do seu aumento.

Para salários superiores a R$1250,00, calcule um aumento de 10%.

Para os inferiores ou iguais, o aumento é de 15%.'''

salario = float(input('Informe o seu salário (formato xxxx.xx): '))
if salario <= 1250:
    nsalario = salario + (salario * 15 / 100)
    print('Seu novo salário com reajuste de 15% é de R${:.2f}'.format(nsalario))
else:
    nsalario = salario + (salario * 10 / 100)
    print('Seu novo salário com reajuste de 10% é de R${:.2f}'.format(nsalario))
print('Tenha um bom dia!')