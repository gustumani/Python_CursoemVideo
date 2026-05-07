m = float(input('Digite o metro: '))

km = m / 1000
hm = m / 100
dam = m / 10
dm = m * 10
cm = m * 100
mm = m * 1000

print('A medida de {}m em quilometro vale {}km'.format(m, km))
print('A medida de {}m em hectômetro vale {}hm'.format(m, hm))
print('A medida de {}m em decâmetro vale {}dam'.format(m, dam))
print('A medida de {}m em decímetro vale {}dm'.format(m, dm))
print('A medida de {}m em centimetro vale {}cm'.format(m, cm))
print('A medida de {}m em milimetro vale {}mm'.format(m, mm))