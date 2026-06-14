# 1er utilizar los modulos 
#Los import siempre al inicio
import modulos

modulos.borrarPantalla()
modulos.funcion1()

nom = "Dani"
ape = "Carreon"

nombre, apellidos = modulos.funcion4(nom, ape)
print(f"Nombre: {nombre}\n Apellidos: {apellidos}")


#2da formar de utilizar modulos

from modulos import borrarPantalla, funcion4

borrarPantalla()

nom = "Dani"
ape = "Carreon"

nombre, apellidos = funcion4(nom, ape)
print(f"Nombre: {nombre}\n Apellidos: {apellidos}")