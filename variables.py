
def saisir_nombre(message):
    while True:
        try:
            nombre = int(input(message))
            return nombre

        except ValueError:
            print("Erreur : veuillez saisir un nombre entier valide.")
            print("Veuillez réessayer !")


def variables():
    name = "atmane"
    print(name)

    a = saisir_nombre("Insérer un numéro 1 : ")
    b = saisir_nombre("Insérer un numéro 2 : ")

    c = a + b

    print("Le résultat est :", c)


variables()
