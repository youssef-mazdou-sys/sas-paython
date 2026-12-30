n = int(input("Départ : "))

etapes = 0
maximum = n

while n != 1:
    if n % 2 == 0:
        n = n // 2
    else:
        n = 3 * n + 1

    etapes += 1
    if n > maximum:
        maximum = n

print(f"{etapes} étapes, maximum {maximum}")
