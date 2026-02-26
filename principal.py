from utencilios import Cuchillo
from vegetales import Tomate, Cebolla
from olla import Olla


class Cocina:
    def __init__(self, tomate, cebolla, olla, pasta, agua):
        self.tomate = tomate
        self.cebolla = cebolla
        self.olla = olla
        self.pasta = pasta
        self.agua = agua

    def verificar_ingredientes(self):
        if self.tomate and self.cebolla and self.olla and self.pasta and self.agua:
            return "Los ingredientes están listos para cocinar"
        else:
            return "Los ingredientes no están listos"


# Zona principal del programa

mi_cuchillo = Cuchillo(30, 5)
mi_cuchillo.atributos()

mi_tomate = Tomate(80, mi_cuchillo)
mi_cebolla = Cebolla(100, mi_cuchillo)

print("Estado del cuchillo después de los cortes:")
mi_cuchillo.atributos()

mi_olla = Olla("pasta")
mi_olla.cocinar()