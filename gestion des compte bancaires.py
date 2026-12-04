class CompteBancaire:
    def __init__(self, titulaire, solde):
        self.titulaire = titulaire
        self.solde = solde

    def afficher_solde(self):
        print("Titulaire :", self.titulaire)
        print("Solde disponible :", self.solde, "Ar")


class CompteEpargne(CompteBancaire):
    def __init__(self, titulaire, solde, taux):
        super().__init__(titulaire, solde)
        self.taux = taux

    def afficher_solde(self):
        super().afficher_solde()
        print("Taux d'intérêt :", self.taux, "%")

    def calculer_interet(self):
        return self.solde * self.taux / 100



compte1 = CompteEpargne("Miora", 500000, 5)


compte1 .afficher_solde()


print("Intérêt :", compte.calculer_interet(), "Ar")