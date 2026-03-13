clientes = []

nome = input('Digite o nome: ')
cpf = input('Digite o CPF: ')
saldo = float(input('Digite o saldo: '))

cliente = {'nome': nome, 'cpf': cpf, 'saldo': saldo}
clientes.append(cliente)

print('\nCLIENTES:')
print(f'Nome: {cliente['nome']} | CPF: {cliente ['cpf']} Saldo: R$ {cliente['saldo']:.2f}')