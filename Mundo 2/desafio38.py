'''Escreva um programa que leia dois números inteiros e compare-os, mostrando na tela uma mensagem:
- O primeiro valor é maior;
- o segundo valor é maior;
- Ambos são iguais.'''

print('-='*20)
print('Bem vindo ao programa de comparação numérica.')
num1 = int(input('Informe o primeiro número: '))
num2 = int(input('Informe o segundo número: '))
print('Os números informados foram {} e {}'.format(num1, num2))

if num1 > num2:
    print('O primeiro número é maior que o segundo. {} é maior que {}.'.format(num1, num2))
elif num1 < num2:
    print('O segundo número é maior que o primeiro. {} é maior que {}.'.format(num2, num1))
else:
    print('Os números são iguais! {} é igual a {}.'.format(num1, num2))
print('Obrigado por utilizar o programa de comparação!')