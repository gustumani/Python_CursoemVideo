salario = float(input('Qual é o seu salário atual? R$'))
nsalario = salario + (salario * 15/100)

print('O salário era R${}, após a aplicação dos 15% de aumento, seu novo salário é R${:.2f}'.format(salario, nsalario))