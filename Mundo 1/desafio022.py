'''Crie um programa que leia o nome completo de uma pessoa e mostre:
- O nome com todas as letras maiusculas e minusculas
- Quantas letras ao todo (sem considerar espaços)
- Quantas letras tem o primeiro nome'''

nc = str(input('Digite seu nome completo: ')).strip()
print(nc.upper())
print(nc.lower())
print(len(nc) - nc.count(' '))
print(len(nc.split()[0]))
