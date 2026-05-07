from math import radians, sin, cos, tan

angulo = float(input("Digite o valor do angulo: "))
seno = sin(radians(angulo))
co = cos(radians(angulo))
tangente = tan(radians(angulo))

print("O valor de seno é {:.2f}".format(seno))
print("O valor de cosseno é {:.2f}".format(co))
print("O valor da tangente é {:.2f}".format(tangente))