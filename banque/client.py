# module client

# La classe Client : un nom + une liste de comptes

 # un client possede plusieurs comptes
class Client :
    def __init__(self, nom):
        self.nom = nom
        self.comptes = []

    def __str__(self):
        return f"Client : {self.nom}"

    def ajouter_compte(self, compte):
        self.comptes.append(compte)

    def total(self):
        return sum(c.solde for c in self.comptes)