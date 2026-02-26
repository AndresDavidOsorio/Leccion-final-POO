class Tomate:
    def __init__(self, vida, cuchillo):
        self.vida = vida
        self.cuchillo = cuchillo
        
        print("Proceso de corte tomate")
        
        while self.vida > 0:
            self.cuchillo.daño(self)
        
        print("Está listo para meter a la olla")


class Cebolla:
    def __init__(self, vida, cuchillo):
        self.vida = vida
        self.cuchillo = cuchillo
        
        print("Proceso de corte cebolla")
        
        while self.vida > 0:
            self.cuchillo.daño(self)
        
        print("Está listo para meter a la olla")