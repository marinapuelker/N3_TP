class Animal:
    def __init__(self, nome, especie, raca, peso):
        self.__nome = nome
        self.__especie = especie
        self.__raca = raca
        self.__peso = peso



    def get_peso(self):
        return self.__peso

    def get_especie(self):
        return self.__especie

    def get_raca(self):
        return self.__raca

    def get_nome(self):
        return self.__nome

    def validar_peso(self, peso):
        if peso < 0:
            return False

    def calcular_banho_tosa(self):
        return 0


   def __str__(self):
       return f"Nome: {self.__nome}, Espécie: {self.__especie}, Raca: {self.__raca}, Peso: {self.__peso}"

#a1 = Animal('Lup', 'cachorro', 'shitzu', 21)

#print(a1)

class Cachorro(Animal):
    def __init__(self, nome, especie, raca, peso, porte, treinado):
        super().__init__(nome, especie, raca, peso)
        self.porte = porte
        self.treinado = treinado

        porte_cachorro = ['pequeno' , 'medio' , 'grande']
        if porte not in porte_cachorro:
            raise ValueError("Porte inválido.")


    def calcular_banho_tosa(self):
        return self.get_peso() * 10


    def __str__(self):
        return f"Nome: {self.__nome}, Espécie: {self.__especie}, Raca: {self.__raca}, Peso: {self.__peso}, Treinado: {self.treinado}, Cachorro: {self.porte_cachorro}"


class Gato(Animal):
    def __init__(self, nome, especie, raca, peso, cor, castrado):
        super().__init__(nome, especie, raca, peso)
        self.cor = cor
        self.castrado = castrado

    def calcular_banho_tosa(self):
        return self.get_peso() * 15

    def __str__(self):
        return f"Nome: {self.__nome}, Espécie: {self.__especie}, Raca: {self.__raca}, Peso: {self.__peso}, Cor: {self.cor}, Castrado: {self.castrado}"






