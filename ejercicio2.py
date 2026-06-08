nota= {
    "Pedro": 5.5,
    "María": 6.2,
    "Juan": 4.8,
    "Ana": 7.0
}

while True:
    name = input("Ingrese su nombre: ").title()

    if name in nota:
     puntuacion = nota[name]
     if puntuacion >= 4.0:
        print(f"La nota de {name} es {puntuacion}. ¡Aprobó!")
        break
     elif puntuacion<4.0:
        print(f"La nota de {name} es {puntuacion}. Reprobó.")
        break
    else:
     print("Alumno no encontrado")

     


