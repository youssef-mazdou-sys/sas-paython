prix = float(input("Prix au compteur : "))
heure = int(input("Heure (0 à 23) : "))
if prix < 0 or heure < 0 or heure > 23:
    print ("Erreur.")
else:
    if heure >= 20 or heure < 6:
        total = prix * 1.5
    else:
        total = prix
    print(f"À payer : {total:.2f} DH")
