"""
Escribir un programa que pregunte al usuario su nombre, edad, dirección y teléfono
y lo guarde en un diccionario. Después debe mostrar por pantalla el mensaje
<nombre> tiene <edad> años, vive en <dirección> y su número de
teléfono es <teléfono>.
"""
persona = {
    "nombre": input("Introduce tu nombre: "),
    "edad": input("Introduce tu edad: "),
    "dirección": input("Introduce tu dirección: "),
    "teléfono": input("Introduce tu teléfono: "),
}

print(
    f"{persona['nombre']} tiene {persona['edad']} años, vive en {persona['dirección']} y su número de teléfono es {persona['teléfono']}."
)
