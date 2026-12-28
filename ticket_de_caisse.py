article = input("Article : ")
prix = float(input("Prix : "))
quantite = int(input("Quantité : "))
remise_pourcentage = float(input("Remise en % : "))

total = prix * quantite

montant_remise = total * remise_pourcentage / 100

prix_a_payer = total - montant_remise

print(f"{quantite} x {article}")
print(f"Total   : {total:.2f} DH")
print(f"Remise  : {montant_remise:.2f} DH")
print(f"À payer : {prix_a_payer:.2f} DH")