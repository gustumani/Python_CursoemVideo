largura = float(input('Qual a largura da parede? '))
altura = float(input('Qual a altura da parede? '))
area = largura * altura
litros = area / 2

print('A área total para pintura é de {}m2. Você precisará de {:.2f} litros de tinta.'.format(area, litros))