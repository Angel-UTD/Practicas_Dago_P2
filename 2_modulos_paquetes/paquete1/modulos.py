# Un módulo es simplemente un archivo con extensión .py que contiene código de Python (funciones, clases, variables, etc.).


def borrarpantalla():
    print("\033c")


def nh():
    nom = input("Ingresa tu nombre: ")
    ape = input("Ingresa tu apellido: ")
    return nom, ape