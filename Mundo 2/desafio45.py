'''Crie um programa que faça o computador jogar jokenpô com você.'''

from random import randint
from time import sleep

print('-=' * 20)
print('Bem vindo ao Jokenpô!')
print('-=' * 20)

print('Você sabe jogar Jokenpô?')
print('As regras são simples:')
print('Temos 3 objetos, a PEDRA, o PAPEL e a TESOURA.')
print('A PEDRA ganha da TESOURA, a TESOURA ganha do PAPEL e o PAPEL ganha da PEDRA.')
print('Escolha um dos três objetos e veja se consegue ganhar do computador.')

objetolista = ['PEDRA', 'PAPEL', 'TESOURA']
objetopc = randint(0,len(objetolista)-1)
objselecionadopc = objetolista[objetopc]
objuser = str(input('Qual objeto você escolhe? ').strip())
objuser = objuser.upper()
print('Processando...')
sleep(3)
if objuser == objselecionadopc:
    print('O computador jogou {} e você jogou {}.'.format(objselecionadopc, objuser))
    print('Houve um empate!')
elif objuser == 'PEDRA' and objselecionadopc == 'PAPEL':
    print('O computador jogou {} e você jogou {}.'.format(objselecionadopc, objuser))
    print('O computador ganhou!')
elif objuser == 'PAPEL' and objselecionadopc == 'TESOURA':
    print('O computador jogou {} e você jogou {}.'.format(objselecionadopc, objuser))
    print('O computador ganhou!')
elif objuser == 'TESOURA' and objselecionadopc == 'PEDRA':
    print('O computador jogou {} e você jogou {}.'.format(objselecionadopc, objuser))
    print('O computador ganhou!')
else:
    print('O computador jogou {} e você jogou {}.'.format(objselecionadopc, objuser))
    print('Parabéns, você ganhou!')
print('-=' * 20)
print('Acabou o Jogo!')
print('-=' * 20)


