'''Desenvolva um programa que leia o comprimento de três retas e diga ao usuário se elas podem ou não formar um triângulo.'''

m1 = float(input('Informe a primeira reta: '))
m2 = float(input('Informe a segunda reta: '))
m3 = float(input('Informe a terceira reta: '))

if m1 < m2 + m3 and m2 < m1 + m3 and m3 < m1 + m2:
    print('O triângulo pode ser formado com as retas informadas.')
else:
    print('O triângulo não pode ser formado com as retas informadas.')
print('Obrigado e tenha um bom dia!')