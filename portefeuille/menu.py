# module menu
# menu console (déposer, retirer, voir le solde, quitter)
# impport des modules nécessaires

from portefeuille.clients import Client
from portefeuille.comptes import CompteCourant, CompteEpargne
from portefeuille.taux import convertir

def menu():
        client = Client("Halidou")
        cc = CompteCourant("Halidou")
        ce = CompteEpargne("Halidou")
        client.ajouter_compte(cc)
        client.ajouter_compte(ce)
    
        while True:
            print("\n---MENU: Veuillez choisir le code correspondant---")
            print("\nSolde du client: 1- Voir solde")
            print("Compte courant : 2-Déposer  3-Retirer")
            print("Compte épargne : 4-Déposer  5-Retirer  6-Ajouter interêt")
            print("7- Voir mes soldes en EUR")
            print("0- Quitter")
            choix = input("Choix : ")
            try:
                if choix == "1":
                        print(f"Total des comptes de {client.nom} : {client.total()} FCFA / Courant: {cc.solde} FCFA & Epargne: {ce.solde} FCFA")
                elif choix == "2":
                    cc.deposer(float(input("Montant : ")))
                    print(f"Montant déposé. Nouveau solde courant : {cc.solde} FCFA")    
                elif choix == "3":
                    cc.retirer(float(input("Montant : ")))
                    print(f"Montant retiré. Nouveau solde courant : {cc.solde} FCFA")
                elif choix == "4":
                    ce.deposer(float(input("Montant : ")))
                    print(f"Montant déposé. Nouveau solde épargne : {ce.solde} FCFA")
                elif choix == "5":
                    ce.retirer(float(input("Montant : ")))
                    print(f"Montant retiré. Nouveau solde épargne : {ce.solde} FCFA")
                elif choix == "6":
                    ce.ajouter_interet()
                    print(f"Intérêts ajoutés. Nouveau solde épargne : {ce.solde} FCFA")
                elif choix == "7":                                 
                # Appel à l'API et conversion
                    total_eur   = convertir(client.total(), "EUR")
                    courant_eur = convertir(cc.solde, "EUR")
                    epargne_eur = convertir(ce.solde, "EUR")

                    print(f"\nTotal des comptes de {client.nom} : {client.total()} FCFA")
                    print(f"→ Soit environ {total_eur:.2f} EUR (taux du jour)") # :.2f affiche 2 chiffre apres la virgule
                    print(f"Courant : {cc.solde} FCFA  → {courant_eur:.2f} EUR")
                    print(f"Épargne : {ce.solde} FCFA  → {epargne_eur:.2f} EUR")
                elif choix == "0":
                    print("Fin d'opération, au revoir !")
                    break
                else:
                    print("Choix invalide")
            except ValueError as e:
                print("Opération refusée :", e)