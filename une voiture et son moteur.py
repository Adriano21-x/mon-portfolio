class Moteur:
    def __init__(self, marque, puissance):
        self.marque = marque 
        self.puissance = puissance
         
    def demarrer(self):
        print("Le moteur démarre !")
        
class voiture:
    def __init__(self, moteur):
        self.moteur = Moteur
         
    def demarrer(self):
        self.moteur.demarrer()
        
moteur1 = ("Toyota", 150)

voiture1 = voiture(moteur1)

voiture1.demarrer()
        
        
    