'''Escreva um programa que faça o computador pensar em um número inteiro entre 0 e 5 e peça para o usuário tentar
descobrir qual foi o número escolhido pelo computador.

O programa deverá escrever na tela se o usuário venceu ou perdeu.'''

from random import randint
from time import sleep

npc = randint(0,5)
print('O computador pensou em um número entre 0 e 5.')
nuser = int(input('Agora escolha o seu e tente acertar: '))
print('Processando...')
sleep(3)
if nuser == npc:
    print('O computador escolheu o número {} e você escolheu o número {}. Parabéns, você acertou!'.format(npc, nuser))
else:
    print('O computador escolheu o número {}. Você errou!'.format(npc))