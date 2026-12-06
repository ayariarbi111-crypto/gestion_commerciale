ventes = [150.0, 230.5, 89.0, 410.0]
total_ventes = sum(ventes)
moyenne_vente = total_ventes / len(ventes)

print(f"Nombre de ventes : {len(ventes)}")
print(f"Total des ventes : {total_ventes:.2f} DT | Moyenne : {moyenne_vente:.2f} DT")
