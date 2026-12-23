
def variables():
    name = "atmane"
    print(name)

    try:
        a = int(input("tapez un nombre 1 : "))
        b = int(input("tapez un nombre 2 : "))

        c = a + b
        print("Le résultat est :", c)

    except ValueError:
        print("Erreur : veuillez saisir des nombres entiers !")


variables()
