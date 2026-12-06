def calculer_marge(prix_vente, cout_achat):
    marge = prix_vente - cout_achat
    taux_marge = (marge / prix_vente) * 100 if prix_vente != 0 else 0
    return marge, taux_marge

if __name__ == "__main__":
    pv = 120.0
    ca = 80.0
    marge, taux = calculer_marge(pv, ca)
    print(f"Prix de vente : {pv} DT | Coût d'achat : {ca} DT")
    print(f"Marge commerciale : {marge:.2f} DT ({taux:.2f}%)")
