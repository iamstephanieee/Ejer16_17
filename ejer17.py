frase = input("Escribe una frase: ")
palabras = frase.split()

diccionario = {}

for palabra in palabras:
    diccionario[palabra] = palabras.count(palabra)

print(diccionario)