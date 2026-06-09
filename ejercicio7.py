
import os,time
estudiantes = {}

while True:
    print("""Menú
    1. Agregar estudiante
    2. Agregar nota
    3. Mostrar estudiantes
    4. Mostrar promedio de un estudiante
    5. Mostrar todos los promedios
    6. Salir""")
    opc=input("Elija una opción: ")
    os.system("cls")

    if opc=="1":
        while True:
            nombre=input("Ingrese el nombre del estudiante que desea agregar: ").title()
            if nombre in estudiantes: 
             print("Error! el estudiante ya existe.")
             time.sleep(3)
             os.system("cls")

            elif len(nombre)<=3:
                print("Error! debe ingresar un nombre válido")
                time.sleep(3)
                os.system("cls")
            else:
                print(f"El estudiante {nombre} ha sido registrado con éxito")
                estudiantes[nombre] = []
                time.sleep(3)
                os.system("cls")
                break

    elif opc == "2":
        nombre = input("¿A qué estudiante desea agregarle una nota?: ").title()
        if nombre not in estudiantes:
            print(f"Error! El estudiante {nombre} no está registrado.")
            time.sleep(3)
            os.system("cls")
        else:
            while True:
                try:
                    nota = float(input(f"Ingrese la nota para {nombre} (1.0 a 7.0): "))
                    if nota >=1.0 and nota <=7.0:
                        print("Nota registrado con éxito")
                        estudiantes[nombre].append(nota)
                        time.sleep(3)
                        os.system("cls")
                        break
                    else:
                        print("Error! la nota debe ser entre 1.0 a 7.0")
                        time.sleep(3)
                        os.system("cls")
                except ValueError:
                    print("Error! debe ingresar un valor numérico decimal entre 1.0 a 7.0 ")
                    time.sleep(3)
                    os.system("cls")
    elif opc == "3":
        print("===ESTUDIANTES REGISTRADOS===")

        if len(estudiantes) == 0:
            print("No hay estudiantes en el sistema.")
            time.sleep(3)
            os.system("cls")
        else:
            for alumno in estudiantes: 
                print(f"- {alumno}")        

    elif opc == "4":
        print("===PROMEDIO DE UN ESTUDIANTE===")
        nombre = input("Ingrese el nombre del estudiante a consultar: ").title()
        
        if nombre not in estudiantes:
            print(f"Error! El estudiante {nombre} no está registrado.")
            time.sleep(3)
            os.system("cls")
        else:
            notas = estudiantes[nombre]

            if len(notas) == 0:
                print(f"Error! el alumno {nombre} no tiene notas registradas")
                time.sleep(3)
                os.system("cls")
            else:
                promedio = sum(notas) / len(notas)
                print(f"El promedio de {nombre} es: {promedio}")
                time.sleep(3)
                os.system("cls")
    elif opc == "5":
        print("===PROMEDIOS DE LOS ESTUDIANTES===")
        
        if len(estudiantes) == 0:
            print("No hay estudiantes registrados en el sistema.")
        else:
            promedios_calculados = []
            
            for alumno in estudiantes:
                notas_alumno = estudiantes[alumno] 

                if len(notas_alumno) == 0:
                    print(f"- {alumno} -> Sin notas")  
                else:
                    promedio = sum(notas_alumno) / len(notas_alumno)
                    promedio = (promedio)
                    print(f"- {alumno} -> Promedio: {promedio}")
                    promedios_calculados.append([promedio,alumno])

            print("\n===RENDIMIENTO GENERAL===")
            if len(promedios_calculados)>0:
                mejor = max(promedios_calculados) 
                peor = min(promedios_calculados)  
                
                print(f"Mejor promedio: {mejor[1]} con {mejor[0]}")
                print(f"Peor promedio: {peor[1]} con {peor[0]}")
                time.sleep(5)
                os.system("cls")
            else:
                print("Ningún estudiante tiene notas registradas aún.")
                time.sleep(3)
                os.system("cls")
    elif opc == "6":
        print("Saliendo del sistema...")
        time.sleep(2)
        break 
    else:
        print("Opción inválida. Intente de nuevo")
        print("Regresando al menu...")
        time.sleep(3)
        os.system("cls")               