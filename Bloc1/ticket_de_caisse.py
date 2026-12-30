article = input("Article : ")
prix = float(input("Prix : "))
quantite = int(input("Quantité : "))
remise = float(input("Remise en % : "))
total = prix * quantite
remise = total * remise / 100
a_payer = total - remise

print(f"{quantite} x {article}")
print(f"Total   : {total:.2f} DH")
print(f"Remise  : {remise:.2f} DH")
print(f"À payer : {a_payer:.2f} DH")
