#Ejercicio 1: forma 2:
agenda = []

for x in range(3):
    nombre = input(f"Ingrese nombre {x+1}: ")
    telefono = int(input(f"Ingrese teléfono {x+1}: "))
    contacto = {
        "nombre": nombre,
        "telefono": telefono
    }
    agenda.append(contacto)

for x in agenda:
    print( x["nombre"], " -> " , x["telefono"] )