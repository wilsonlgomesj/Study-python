saldo = 2000.00
valor = float (input ('Digite o valor que queira sacar'))
if valor <= 0:
    print ('valor inválido')
elif valor > saldo:
    print ('valor suficiente')
else:
    saldo -= valor # saldo = saldo menos valor
    print(f'saldo {saldo:.2f}')