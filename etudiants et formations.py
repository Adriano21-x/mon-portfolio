class Formation:
    def __init__(self, intitule, duree):
        self.intitule = intitule
        self.duree = duree
        
class Etudiant:
    def __init__(self, nom, age, formation):
        self.nom = nom
        self.age = age
        self.formation = formation
        
    def afficher_informations(self):
        print(f"Etudiant : {self.nom} - Formation : {self.formation.intitule}")
        
formation = Formation("Développement Web", 12)
etudiant1 = Etudiant("Erick", 20, formation)
etudiant2 = Etudiant("Mario", 22, formation)

etudiant1.afficher_informations()
etudiant2.afficher_informations()
        