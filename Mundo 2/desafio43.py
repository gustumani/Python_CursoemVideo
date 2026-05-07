'''Desenvolva uma lógica que leia o peso e altura de uma pessoa, calcule seu IMC e mostra seu status, de acordo com a
tabela abaixo:
- Abaixo de 18.5: Abaixo do peso;
- Entre 18.5 e 25: Peso ideal;
- Entre 25 e 30: Sobrepeso;
- Entre 30 e 40: Obesidade;
- Acima de 40: Obesidade Mórbida'''

print('*--*' * 20)
print('CALCULO DE IMC')
print('*--*' * 20)

peso = int(input('Informe seu peso: '))
altura = int(input('Informe sua altura: '))

imc = (peso / (altura * 2)) * 100
print('Seu IMC é de {:.1f}.'.format(imc))
if imc < 18.5:
    print('Abaixo do peso')
elif imc >= 18.5 and imc <= 25:
    print('Peso ideal')
elif imc >= 25 and imc <= 30:
    print('Sobrepeso')
elif imc >= 30 and imc <= 40:
    print('Obesidade')
else:
    print('Obesidade Mórbida')
print('*--*' * 20)
print('FIM DO PROGRAMA')
print('*--*' * 20)