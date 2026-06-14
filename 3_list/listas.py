import os

#Ejemplo 1 Crear una lista de numeros e imprimir el contenido
numeros = [12,9,13,13,9,20,3,14,15,3,6,6,-5,100,-4,-4]
lista = "["
print(numeros)
for i in numeros:
    lista+=f"{i}, "
print(f"{lista}]")

for n in range(0,len(numeros)):
    lista+=f"{numeros[n]}, "
    
print(f"{lista}]")

n = 0
while n <len(numeros):
    lista+=f"{numeros[n]}, "
    n += 1
print(f"{lista}]")

#Ejemplo 2 Crear una lista de palabras y posteriormente buscar la coincidencia de una palabra 
palabras = ["hola", "NBA", "Ganador", "Perdedor"]

palabra = input("Ingresa la palabra a buscar: ")

if palabra in palabras:
    print("Si esta en la lista")
else:
    print("No esta en la lista")

#2DA FORMA

bandera = False
for i in palabras:
    if i == palabra:
        bandera = True
        
        
if bandera:      
    print("Si esta en la lista")
else:
    print("No esta en la lista")


#3er FORMA
encontre = False
n = 0
while n < len(palabras):
    
    if palabras[n] == palabra:
        encontre = True
    n += 1

if encontre:      
    print("Si esta en la lista")
else:
    print("No esta en la lista")



#Ejemplo 3 Añadir elementos a la lista
lista = []
true = "S"
while true == "S":
    valor = input("Dame un valor de la lista ").upper().strip()
    lista.append(valor)
    true = input("¿Deseas añadir otro elemento a la lista? (S/N) ").upper().strip()
  

#Ejemplo 4 Crear una lista multidimensional que permita almacenar el nombre y telefono de una agenda

agenda = [
    ["Carlos", "6181234567"],
    ["Juan", "6182334567"],
    ["Tony", "61823423323"]
]

print(agenda)

for r in range(0,3):
    for c in range(0,2):
        agenda[r][c]

for r in range(0,3):
    for c in range(0,2):
        print(agenda[r][c])
