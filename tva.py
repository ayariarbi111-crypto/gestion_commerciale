def calculer_tva(prix_ht, taux_tva=19):
    montant_tva = prix_ht * (taux_tva / 100)
    prix_ttc = prix_ht + montant_tva
    return montant_tva, prix_ttc

if __name__ == "__main__":
    ht = 100.0
    taux = 19
    tva, ttc = calculer_tva(ht, taux)
    print(f"Prix HT : {ht} DT | Taux TVA : {taux}%")
    print(f"Montant TVA : {tva:.2f} DT | Prix TTC : {ttc:.2f} DT")
