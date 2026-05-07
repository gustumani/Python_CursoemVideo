'''Faça um programa que leia o ano de nascimento de um jovem e informe, de acordo com sua idade:
- Se ele ainda vai se alistar ao serviço militar;
- Se é hora de se alistar;
- Se já passou do tempo para o alistamento.

Seu programa também deverá mostrar o tempo que falta ou que passou do prazo.'''

from datetime import date

nascimento = int(input('Informe o ano de nascimento: '))
alista = 18
falta = (date.today().year - nascimento - alista) * -1
perdeu = (date.today().year - nascimento) - alista

if date.today().year - nascimento == 18:
    print('Parabéns, você tem 18 anos! Está na hora de se alistar!')
elif date.today().year - nascimento < 18:
    print('Ainda falta {} ano(s) para você se alistar!'.format(falta))
elif date.today().year - nascimento >= 18:
    print('Você perdeu o prazo de alistamento por {} ano(s)'.format(perdeu))
print('*---FIM DO PROGRAMA---*')

