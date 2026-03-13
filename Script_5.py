saldo = 5000
while True:
    menu = int(input ('Digite 1 para sacar\nDigite 2 para depositar\nDigite 3 para imprimir\nDigite 0 para sair'))
    if menu == 3:
        print(f'saldo: {saldo}')
    elif menu == 0:
        print ('programa encerrado')
        break
    if menu == 1:
        valor_sacar = float(input ('Digite o valor que queira sacar: '))
        if valor_sacar <= 0:
            print ('valor invalido')
        elif valor_sacar > saldo:
            print ('saldo insuficiente')
        else:
            saldo -= valor_sacar
            print(f'saldo pós operação: {saldo}')
    if menu == 2:
        valor_depositar = float(input ('Digite o valor que depositar: '))
        if valor_depositar <= 0:
            print ('MAO DE VACA')
        else:
            saldo += valor_depositar
            print(f'saldo final: {saldo}')