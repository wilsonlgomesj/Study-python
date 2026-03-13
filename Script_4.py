nomes = ['Ana', 'ADALBERTO']
nomes.append('Carol')
nomes.remove('Carol')
print(nomes[1])
print (len(nomes))
for i in range(len(nomes)):
    print(nomes[i])

for nome in nomes:
    print(nome)
contador = 0
while contador < len(nomes): # Mostra o tamanho da lista
    print(nomes[contador])
    contador = contador + 1
