secret = 37
essais = 0

while True:
    nombre = int(input("Ton nombre : "))
    essais = essais + 1

    if nombre == secret:
        print("Bravo, trouvé en", essais, "essais")
        break
    elif nombre < secret:
        print("Trop petit")
    else:
        print("Trop grand")
        
        
        
        




