capital = 1000.0
taux = 5.0
duree = 1.0

interets = (capital * taux * duree) / 100
montant_total = capital + interets

print(f"Capital : {capital} DT | Taux : {taux}% | Durée : {duree} an(s)")
print(f"Intérêts : {interets:.2f} DT | Total : {montant_total:.2f} DT")
