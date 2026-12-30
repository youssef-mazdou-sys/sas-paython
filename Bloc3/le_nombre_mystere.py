secret = 37 
essais = 0 
while True: 
    nombre = int(input("Ton nombre :"))
    essais += 1 
    if nombre < secret:
        print ("Trop petit")
    elif nombre > secret:
        print("Trop grand")
    else:
        print(f"Bravo en trouvé {essais} essais")
        break
