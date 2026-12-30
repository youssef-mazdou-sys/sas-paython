note = float(input("Note sur 20 : "))
if note < 0 or note > 20:
    print ("Note invalide")
elif note >= 16:
    print("Très bien")
elif note >= 14:
    print("Bien")
elif note >= 12:
    print("Assez bien")
elif note >= 10:
    print("Passable")
else:
    print("Non admis")