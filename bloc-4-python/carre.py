def est_carre_parfait(nombre):
    i = 0

    while i * i <= nombre:
        if i * i == nombre:
            return True

        i = i + 1

    return False