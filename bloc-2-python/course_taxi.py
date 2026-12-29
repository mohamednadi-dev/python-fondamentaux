prix = float(input("prix ou compteur : "))
heure = int(input("heure (0 a 23) : "))

if prix < 0 or heure < 0 or heure > 23:
    print("Erreur : données invalides")
else:
    if heure >= 20 or heure <=6:
        prix_a_payer = prix * 1.5
    else :
       prix_a_payer = prix
    
    print(f"a payer :{prix_a_payer:.2f} DH")