"""
Escribir un programa que guarde en una variable el diccionario {'Euro':'€',
'Dollar':'$', 'Yen':'¥'}, pregunte al usuario por una divisa y muestre su
símbolo o un mensaje de aviso si la divisa no está en el diccionario.
"""
divisa = dict([
    ('Euro','€'),
    ('Dollar','$'), 
    ('Yen','¥'),
    ])
consulta = input('Ingresa la divisa deseada para saber su simbolo (Euro , Dollar , Yen , etc  ) >> ')
if consulta in divisa:
    print(divisa[consulta])
else:
    print("Divisa no registrada en el diccionario , prueba de nuevo con otra .")