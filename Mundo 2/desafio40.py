'''Crie um programa que leia duas notas de um aluno e calcule sua média, mostrando uma mensagem no final, de acordo com
a média atingida:
- Média abaixo de 5.0: REPROVADO
- Média entre 5.0 e 6.9: RECUPERAÇÃO
- Média 7.0 ou superior: APROVADO'''

print('*--*'*20)
print('Bem vindo ao programa de Média de Notas!')
print('*--*'*20)

n1 = float(input('Primeira nota do aluno: '))
n2 = float(input('Segunda nota do aluno: '))

m = (n1 + n2) / 2

if m < 5.0:
    print('Infelizmente, a sua nota, que foi {:.2f}, ficou abaixo da média esperada. Você está REPROVADO!'.format(m))
elif m <= 6.9:
    print('Você ainda tem uma chance! A sua nota foi {:.2f}, que ficou abaixo da média esperada. Venha para a RECUPERAÇÃO!'.format(m))
elif m >= 7.0:
    print('Parabéns! Sua nota foi de {:.2f}. Boas férias!'.format(m))
print('Obrigado por utilizar o programa de Média de Notas!')