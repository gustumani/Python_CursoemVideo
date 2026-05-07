# Ordem de Precedência
# 1º - ()
# 2º - ** - Potência
# 3º - *, /, //, %
# 4º - +, -

def operacao():

    print('Olá, bem vindo a sua calculadora!')
    print('Qual operação aritmética você quer usar hoje?')
    print('1 - Adição')
    print('2 - Subtração')
    print('3 - Multiplicação')
    print('4 - Divisão')
    print('5 - Resto da Divisão')
    print('6 - Divisão Inteira')
    print('7 - Potência')
    print('8 - Sair')
    funcao = int(input('Selecione a operação aritmética: '))
    print('Você selecionou a {}.'.format(funcao))

    if funcao == 1:
        n1 = int(input('Digite o primeiro número: '))
        n2 = int(input('Digite o segundo número: '))
        s = n1 + n2
        print('O valor da soma entre {} e {} é {}'.format(n1, n2, s))

    if funcao == 2:
        n1 = int(input('Digite o primeiro número: '))
        n2 = int(input('Digite o segundo número: '))
        s = n1 - n2
        print('O valor da subtração entre {} e {} é {}'.format(n1, n2, s))

    if funcao == 3:
        n1 = int(input('Digite o primeiro número: '))
        n2 = int(input('Digite o segundo número: '))
        s = n1 * n2
        print('O valor da multiplicação entre {} e {} é {}'.format(n1, n2, s))

    if funcao == 4:
        n1 = int(input('Digite o primeiro número: '))
        n2 = int(input('Digite o segundo número: '))
        s = n1 / n2
        print('O valor da divisão entre {} e {} é {}'.format(n1, n2, s))

    if funcao == 5:
        n1 = int(input('Digite o primeiro número: '))
        n2 = int(input('Digite o segundo número: '))
        s = n1 % n2
        print('O valor do resto da divisão entre {} e {} é {}'.format(n1, n2, s))

    if funcao == 6:
        n1 = int(input('Digite o primeiro número: '))
        n2 = int(input('Digite o segundo número: '))
        s = n1 // n2
        print('O valor da divisão inteira entre {} e {} é {}'.format(n1, n2, s))

    if funcao == 7:
        n1 = int(input('Digite o primeiro número: '))
        n2 = int(input('Digite o segundo número: '))
        s = n1 ** n2
        print('O valor da potência entre {} e {} é {}'.format(n1, n2, s))

    if funcao == 8:
        print('Obrigado por utilizar a calculadora!')
        exit()

while True:
    operacao()

    reiniciar = input('Deseja realizar mais alguma operação? Escolha 1 para "Sim" e 2 para "Não" ')
    if reiniciar != '1':
        print("Finalizando... Tchau!")
        break
