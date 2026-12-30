volume = float(input("Volume en m³ : "))

if volume < 0:
    print("Erreur : volume négatif.")
elif volume <= 6:
    total = volume * 2
    print(f"À payer : {total:.2f} DH")
elif volume <= 20:
    total = 6 * 2 + (volume - 6) * 5
    print(f"À payer : {total:.2f} DH")
else:
    total = 6 * 2 + 14 * 5 + (volume - 20) * 8
    print(f"À payer : {total:.2f} DH")
