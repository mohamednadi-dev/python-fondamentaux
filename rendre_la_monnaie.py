
montant = int(input("Monnaie à rendre : "))

billets_50 = montant // 50
montant = montant % 50

billets_20 = montant // 20
montant = montant % 20

pieces_10 = montant // 10
montant = montant % 10

pieces_5 = montant // 5
montant = montant % 5

pieces_2 = montant // 2
montant = montant % 2

pieces_1 = montant

print(f"Billets de 50 : {billets_50}")
print(f"Billets de 20 : {billets_20}")
print(f"Pièces de 10 : {pieces_10}")
print(f"Pièces de 5 : {pieces_5}")
print(f"Pièces de 2 : {pieces_2}")
print(f"Pièces de 1 : {pieces_1}")
