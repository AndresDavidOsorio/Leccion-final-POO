class Cuchillo:
    def __init__(self, fuerza, filo):
        self.fuerza = fuerza
        self.filo = filo
        self.filo_maximo = 5 
    
    def atributos(self):
        print("Fuerza del cuchillo:", self.fuerza)
        print("Filo del cuchillo:", self.filo)
    
    def afilar(self):
        print("Afilando cuchillo")
        self.filo = self.filo_maximo
        print("Filo del cuchillo restaurado a", self.filo)
    
    def daño(self, objetivo):
        if self.filo <= 0:
            print("Cuchillo quedó inútil, sacando filo para seguir cortando")
            self.afilar()  

        daño = self.fuerza
   
        if objetivo.vida < daño:
            daño = objetivo.vida
        
        objetivo.vida -= daño
        self.filo -= 1
        
        print("El cuchillo hizo", daño)
        print("Vida restante:", objetivo.vida)
        print("Filo restante:", self.filo)
        
        return daño