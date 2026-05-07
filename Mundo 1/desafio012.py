preco = float(input('Qual é o preço do produto? R$'))
npreco = preco - (preco * 5/100)

print('O produto que custava R${}, após a aplicação do desconto de 5%, agora custa R${:.2f}'.format(preco, npreco))