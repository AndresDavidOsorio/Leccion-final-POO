class Olla:
    def __init__(self, pasta):
        self.pasta = pasta
        self.coccion = 0  
    
    def cocinar(self):
        print("Empezando la cocción de los ingredientes")
        
        while self.coccion < 100 and input("¿Desea seguir cocinando? si o no: ") == "si":
            
            self.coccion += 10
            
            if self.coccion > 100:
                self.coccion = 100
            
            print("Nivel de cocción actual:", self.coccion, "%")
        
        if self.coccion == 100:
            print("Combate culinario finalizado, la pasta ha sido servida con éxito")
        else:
            print("La cocción de la pasta quedó", self.coccion, "%")