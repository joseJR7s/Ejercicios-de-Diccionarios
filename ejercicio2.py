nota= {
    "Pedro": 5.5,
    "María": 6.2,
    "Juan": 4.8,
    "Ana": 7.0
}

while True:
    name = input("Ingrese su nombre: ").title()

    if name in nota:
     print(f"La nota de {name} es {nota[name]}")
     break
    else:
     print("Alumno no encontrado")


