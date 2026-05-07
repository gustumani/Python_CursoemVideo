'''Escreva um programa que leia um número inteiro qualquer e peça para o usuário escolher qual será a base de conversão:
- 1 para binário: bin(num)
- 2 para octal: oct(num)
- 3 para hexadecimal: hex(num)'''

print('-='*20)
print('Bem vindo ao programa de conversão de números inteiros.')
print('Digite qual função você deseja utilizar:')
print('1 - Decimal para Binário')
print('2 - Decimal para Octal')
print('3 - Decimal para Hexadecimal')
funcao = int(input('Escolha: '))
print('Você escolheu a função {}'.format(funcao))
num = int(input('Agora informe o número que deseja converter: '))

if funcao == 1:
    numbin = bin(num)
    print('O número {} convertido para binário é {}'.format(num, numbin))
elif funcao == 2:
    numoctal = oct(num)
    print('O número {} convertido para octal é {}'.format(num, numoctal))
elif funcao == 3:
    numhex = hex(num)
    print('O número {} convertido para hexadecimal é {}'.format(num, numhex))
print('Obrigado por utilizar o programa de conversão!')