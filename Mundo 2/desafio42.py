'''Refaça o desafio 35 dos triângulos, acrescentando o recurso de mostrar que tipo de triângulo será formado:
- Equilátero: Todos os lados iguais;
- Isósceles: Dois lados iguais;
- Escaleno: Todos os lados diferentes.'''

m1 = float(input('Informe a primeira reta: '))
m2 = float(input('Informe a segunda reta: '))
m3 = float(input('Informe a terceira reta: '))

if m1 < m2 + m3 and m2 < m1 + m3 and m3 < m1 + m2:
    triangulo = True
    print('O triângulo pode ser formado com as retas informadas.')
else:
    triangulo = False
    print('O triângulo não pode ser formado com as retas informadas.')
if triangulo == True and m1 == m2 == m3:
    print('O triângulo será um Equilátero.')
elif triangulo == True and m1 != m2 == m3:
    print('O triângulo será um Isósceles.')
elif triangulo == True and m1 != m2 != m3:
    print('O triângulo será um Escaleno.')
print('*--*' * 20)
print('Obrigado e tenha um bom dia!')