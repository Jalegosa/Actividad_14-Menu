from unicodedata import numeric

print(" -------- CARRERA UDEO 2025 --------")

#def participante():

def quick_sort(lista):
    if len(lista) <=1:
        return lista

    pivote = lista[0]
    menores = [x for x in lista[1:] if x[1]["nombre"] < pivote[1]["nombre"]]
    iguales = [x for x in lista if x[1]["nombre"] == pivote[1]["nombre"]]
    mayores = [x for x in lista[1:] if x[1]["nombre"] > pivote[1]["nombre"]]

    return quick_sort(menores) + iguales + quick_sort(mayores)

while True:
    print("\n  ----- MENÚ ----- ")
    print("1. Agregar participante.")
    print("2. Mostrar participantes ordenados por nombre.")
    print("3. Mostrar participantes ordenados por edad")
    print("4. Salir")

    op = input("Por favor elige una opción: ")

    if op == "1":
        #funcion agregar participantes
        pass
    elif op == "2":
        #funcion para ordenar por nombre
        pass
    elif op == "3":
        #funcion para mostrar los participantes
        pass
    elif op == "4":
        print("Adiós")
        break
    else:
        print("Opción invalida.  Intente nuevamente.")



"""
numero = input("Ingrese el número del participante: ")
nombre = input("Ingrese el nombre del participante: ")
edad = int(input("Ingrese la edad del participante: "))
cat = input("Ingrese la categoría:  (juvenil/adulto/máster)")

participante = {
    "numero" = numero,
     "nombre"  = nombre,
     "edad" = edad,
             "cat" cat
}
"""