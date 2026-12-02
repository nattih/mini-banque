# module comptes

# Les classes de comptes : Compte, CompteCourant, CompteEpargne

class Compte :
    def __init__(self, titulaire, solde=0):
        self.titulaire = titulaire
        self._solde = solde 

    def __str__(self):
        return f"{self.titulaire} a {self.solde} FCFA dans son compte"
    
    @property
    def solde(self):
        return self._solde
    
    # valider les opérations : deposer et retirer

    def deposer(self, montant) : 
        if montant <= 0 : 
            raise ValueError ("Le montant doit être positif et supérieur à 0")
        self._solde += montant

    def retirer (self, montant):
        if montant <=0 :
            raise ValueError("Le montant doit être positif")
        if montant > self.solde:
            raise ValueError("Solde insuffisant")
        self._solde -= montant

# Ajouter CompteCourant

class CompteCourant(Compte):
    def __init__(self, titulaire, solde=0, decouvert = 5000):
        super().__init__(titulaire, solde)
        self.decouvert = decouvert

    def retirer(self, montant):
        if montant <= 0: 
            raise ValueError ("Le montant doit être positif")
        if montant > self._solde + self.decouvert : 
            raise ValueError("Découvert dépassé")
        self._solde -= montant

#  Ajouter CompteEpargne
class CompteEpargne(Compte):
    def __init__(self, titulaire, solde=0, taux = 0.03):
        super().__init__(titulaire, solde)
        self.taux = taux

# definir taux d'interêt    
    def ajouter_interet(self):
        self._solde += self._solde*self.taux