class Livre:
    def __init__(self, titre, auteur, annee):
        self.titre = titre
        self.auteur = auteur
        self.annee = annee
        
    def afficher_details(self):
        print(f"Titre : {self.titre} Auteur : {self.annee}")
    
class Bibliotheque:
    def __init__(self, nom, ville):
        self.nom = nom
        self.ville = ville
        self.livre = []
        
    def ajouter_livre(self, livre):
        self.livre.append(livre)
        
    def afficher_catalogue(self):
        print(f"Catalogue de la {self.nom} ({self.ville})")
        print("-" * 60)
        for livre in self.livre:
            livre.afficher_details()
            
livre1 = Livre("Presque-Songes", "Jean joseph Rabearivelo", 1934)
livre2 = Livre("Antsa", "Jaques Rabemananjara", 1948)
livre3 = Livre("Le bain des reluiques", "Michèle Rakotoson", 1988)
livre4 = Livre("Nour, 1947", "Jean-Luc Raharimanana", 2001)

biblio = Bibliotheque("Bibliothèque Nationale", "Antananarivo")
biblio.ajouter_livre(livre1)
biblio.ajouter_livre(livre2)
biblio.ajouter_livre(livre3)
biblio.ajouter_livre(livre4)

biblio.afficher_catalogue()

        