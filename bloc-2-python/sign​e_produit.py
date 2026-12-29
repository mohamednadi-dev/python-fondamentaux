nombre1 = float(input("entre premier nombre :"))
nombre2 = float(input("entre dexieme nombre :"))

if nombre1 == 0 or nombre2 == 0 :
    print("produit null")
elif(nombre1 >0 and nombre2 >0) or (nombre1 <0 and nombre2 <0):
    print("produit positif ")
else :
    print("produit negatif")