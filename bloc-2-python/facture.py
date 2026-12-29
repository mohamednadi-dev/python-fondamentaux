volume = float(input("volume en m³ : "))
if volume < 0:
    print("Volume invalide")

elif volume <= 6:
    prix = volume * 2
    print(f"À payer : {prix:.2f} DH")

elif volume <= 20:
    prix = 6 * 2 + (volume - 6) * 5
    print(f"À payer : {prix:.2f} DH")

else:
    prix = 6 * 2 + 14 * 5 + (volume - 20) * 8
    print(f"À payer : {prix:.2f} DH")