# Diccionarios 
a = {
    "Nombre": "Emilio",
    "Edad": 20,
    "Domicilio": "Av. Los patos",
    "Telefono": 442343527,
    #Elemnto que se le agrego a emilio
    "Correo": "rzce23@gmail.com"
}

n={
    "Nombre": "Erick",
    "Edad": 22,
    "Domicilio": "Puerta de Palmillas",
    "Telefono": 4423567812
}
print(a)
# Modificar un valor del DICCIONARIO
a["Edad"] = 21
print(a)
# Borrar un elemento del DICCIONARIO
del a["Nombre"]
print(a)
# Agregar un elemento al diccionario
a["Titulo"] = "Ing.TI"
print(a)

print(a.keys())
for clave in a.keys():
    print(clave)
for valor in a.values():
    print(valor)
for clave, valor in a.items():
    print(clave, "-", valor)
#Agregar elemento a emilio
a.pop("Correo")
# Borrar el elemento del diccionario
del a["Telefono"]
# Modificar la edad de Emilio
a["Edad"] = 40
print(n)

