a = float(input("Premier nombre : "))
b = float(input("Deuxième nombre : "))
if a == 0 or b == 0:
    print("Produit nul")
elif (a > 0 and b > 0) or (a < 0 and b < 0):
    print("Produit positif")
else:
    print("Produit négatif")
