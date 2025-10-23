# crea un diccionario con los datos basicos de una persona
persona = {
    "nombre": "Juan",
    "edad": 30,
    "ciudad": "Madrid"
}

print(persona)
# se accede al nombre del diccionario

print(persona["nombre"])


# se modifica la edad

persona["edad"] = 35

# se agrega una nueva propiedad

persona["Titulo"]= "Ingeniero de sistema"

print(persona)