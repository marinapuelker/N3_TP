from Animal import Animal
from Animal import Cachorro
from Animal import Gato


nome = int(input('Digite o nome do cachorro: '))
especie = int(input('Digite a espécie do cachorro: '))
raca = int(input('Digite a raça do cachorro: '))
peso = float(input('Digite o peso do cachorro: '))
porte = int(input('Digite o porte do cachorro: '))
treino = int(input('O cachorro é treinado?'))


cachorro = Cachorro(nome, especie, raca, peso, porte, treino)

nome.append(cachorro)
especie.append(cachorro)
raca.append(cachorro)
peso.append(cachorro)
porte.append(cachorro)
treino.append(cachorro)


print("Cachorro cadastrado")

nome = int(input('Digite o nome do gato: '))
especie = int(input('Digite a espécie do gato: '))
raça = int(input('Digite a raça do gato: '))
peso = float(input('Digite o peso do gato: '))
cor = int(input('Digite a cor do gato: '))
castrado = int(input('O cachorro é castrado?'))

gato = Gato(nome, especie, raca, peso, cor, castrado)

nome.append(gato)
especie.append(gato)
raca.append(gato)
peso.append(gato)
cor.append(gato)
castrado.append(gato)



print("Gato cadastrado")



