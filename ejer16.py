cumple = {
    "Ada Lovelace": "10/12/1815",
    "Guido Van Rossum": "31/01/1956",
    "Ken Thompson": "04/02/1943",
    "James Gosling": "19/05/1955",
    "Niklaus Wirth": "15/02/1934"
}

print("Nombres disponibles:")
for nombre in cumple:
    print(nombre)

nombre = input("¿De quién quieres saber el cumpleaños? ")

print("El cumpleaños es:", cumple.get(nombre, "No está en el diccionario"))