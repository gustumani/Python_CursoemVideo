'''Condições Simples e Complexas (If e Else)'''

'''tempo = int(input('Quantos anos tem seu carro? '))
if tempo <= 3:
    print('Carro novo')
else:
    print('Carro velho')
print('--Fim--')

tempo = int(input('Quantos anos tem seu carro? '))
print('Carro novo') if tempo <= 3 else print('Carro velho')
print("---FIM---")'''

nome = str(input('Qual é seu nome?'))
if nome == 'Gustavo':
    print('Que nome lindo você tem!')
else:
    print('Que nome comum!')
print('Bom dia, {}'.format(nome))

n1 = float(input('Digite a primeira nota: '))
n2 = float(input('Digite a segunda nota: '))
m = (n1 + n2)/2
print('A sua note média foi {:.1f}'.format(m))
if m >= 6.0:
    print('Sua média foi boa!')
else:
    print('Sua média foi baixa, precisa estudar mais!')