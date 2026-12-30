a = float(input("a : "))
b = float(input("b : "))
c = float(input("c : "))

if a == 0 or b == 0 or c == 0:
    print("nul")
else:
    negatifs = 0
    if a < 0:
        negatifs += 1
    if b < 0:
        negatifs += 1
    if c < 0:
        negatifs += 1

    if negatifs % 2 == 0:
        print("positif")
    else:
        print("négatif")
