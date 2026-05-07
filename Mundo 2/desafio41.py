'''A Confederação Nacional de Natação precisa de um programa que leia o ano de nascimento de um atleta e mostra sua categoria,
de acordo com a idade:

- Até 9 anos: MIRIM;
- Até 14 anos: INFANTIL;
- Até 19 anos: JUNIOR;
- Até 20 anos: SÊNIOR;
- Acima de 20 anos: MASTER.'''

from datetime import date
print('*--*' * 20)
print('Olá, seja bem vindo ao sistema de classificação de categoria de Natação!')
print('*--*' * 20)
nascimento = int(input('Informe o nascimento do atleta: '))

idade = date.today().year - nascimento

if idade <= 9:
    print('Sua categoria é a MIRIM!')
elif idade <= 14:
    print('Sua categoria é a INFANTIL!')
elif idade <= 19:
    print('Sua categoria é a JUNIOR!')
elif idade <= 20:
    print('Sua categoria é a SÊNIOR!')
else:
    print('Sua categoria é a MASTER!')
print('Obrigado por se candidatar para o time de natação da Confederação!')

