
class Zoologico:
    def __init__(self,perro,gato,elefante,vaca,lobo,zorro):
        self.perro = perro
        self.gato = gato
        self.__elefante = elefante    
        self.vaca = vaca
        self.lobo = lobo    
        self.__zorro = zorro
        print("Esta es mi granja")


    def alimentar(self):
        print(f"alimentar: {self.vaca}")

    def dormir(self):
        print(f"dormir: {self.__zorro}")

    def limpiar(self):
        print(f"limpiar: {self.lobo}")

granja = Zoologico("Dorian","pedro","rafael","marco","ivan","juan")

granja.alimentar()
granja.dormir()
granja.limpiar()
