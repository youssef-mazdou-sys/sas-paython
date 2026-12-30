montant = int(input("Monnaie à rendre : "))

billets_50 = montant // 50
reste = montant % 50
billets_20 = reste // 20
reste = reste % 20
pieces_10 = reste // 10
reste = reste % 10
pieces_5 = reste // 5
reste = reste % 5
pieces_2 = reste // 2
pieces_1 = reste % 2

print(f"Billets de 50 : {billets_50}")
print(f"Billets de 20 : {billets_20}")
print(f"Pièces de 10 : {pieces_10}")
print(f"Pièces de 5 : {pieces_5}")
print(f"Pièces de 2 : {pieces_2}")
print(f"Pièces de 1 : {pieces_1}")
