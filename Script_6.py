saldo = 8500

def classificar_conta(saldo):
    if saldo >= 10000:
        return "Black"
    elif saldo >= 1000:
        return 'Premium'
    else:
        return 'Básica'

while True:
    menu = int(input('Digite 1 para sacar\nDigite 2 para depositar\nDigite 3 para imprimir\nDigite 0 para sair'))
    if menu == 3:
        print(f'\nsaldo: R${saldo:.2f}')
        print (f'Tipo da conta:{classificar_conta(saldo)})')

        if saldo < 0:
                print ('Status: cliente inadimplente')
        else:
            print ('Status: cliente regular')
    elif menu == 0:
        print ('Programa encerrado')
        break
    elif menu == 1:
        valor_sacar = float(input('Digite o valor que queira sacar'))


        if valor_sacar <= 0:
            print ('valor inválido')
        elif saldo < 0:
            print ('Saque Bloqueado: conta com saldo negativo')
        elif valor_sacar > 5000:
            print ('Saue bloqueado: valor excede R$ 5.000')
        elif valor_sacar > saldo:
            print ("saldo insuficiente")
        else:
            saldo -= valor_sacar
            print (f'saldo após operação: R${saldo:.2f}')

    elif menu == 2:
            valor_depositar = float(input('Digite o valor que depositar'))


            if valor_depositar <= 0:
                print ('Valor inválido')
            else:
                saldo += valor_depositar
                print(f'Saldo: {saldo:.2f}')
    else:
        print ('Opção inválida')