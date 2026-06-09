import os, time

estudiantes = []

while True:
    print("""Gestión de Estudiantes
    1. Agregar estudiante
    2. Buscar estudiante
    3. Eliminar estudiante
    4. Mostrar estudiantes
    5. Salir""")
    opc=input("Seleccione una opción: ")
    
    if opc=="1":
        while True:
            try:
                agregar=int(input("Cuantos estudiantes desea agregar?: "))
                if agregar>0:
                    break
                else:
                    print("Error! debe ingresar un número válido")
                    time.sleep(3)
                    os.system("cls")  
            except ValueError:
                print("Error! debe ingresar un número entero")
                time.sleep(3)
                os.system("cls") 
        for x in range(agregar):
            nombre=input(f"Ingrese el nombre del estudiante n{x+1}: ").title()
            if len (nombre)>3:
                estudiantes.append(nombre)
            else:
                print("Error! nombre inválido")
                time.sleep(3)
                os.system("cls")                     
    elif opc=="2":
            nemo=input("Ingrese el nombre del estudiante que desea buscar: ").title()
            if nemo in estudiantes:
                print(f"El estudiante {nemo} ha sido encontrado correctamente")
                print("Regresando al menu...")
                time.sleep(3)
                os.system("cls")    
            else:
                print(f"Error! El estudiante {nemo} no se encuentra en la lista")
                print("Regresando al menu...")
                time.sleep(3)
                os.system("cls")
    elif opc=="3":
        eliminar = input("Ingrese el nombre del estudiante que desea eliminar: ").title()
        if eliminar in estudiantes:
            print(f"El estudiante {eliminar} ha sido eliminado correctacmente")
            estudiantes.remove(eliminar)
            print("Regresando al menu...")
            time.sleep(3)
            os.system("cls") 
        else:
            print(f"Error! El estudiante {eliminar} no se encuentra en la lista ")
            print("Regresando al menu...")
            time.sleep(3)
            os.system("cls")
    elif opc=="4":
        if len(estudiantes) == 0:
            print("La lista está vacía. No hay estudiantes registrados.")
            print("Regresando al menu...")
            time.sleep(3)
            os.system("cls") 
        else:
            print("\n---LISTA ACTUAL DE ESTUDIANTES---")
            for estudiante in estudiantes:
                print(f"- {estudiante}")
            print("Regresando al menu...")
            time.sleep(5)
            os.system("cls")  
    elif opc == "5":
        print("Saliendo del sistema...")
        time.sleep(2)
        break 
    else:
        print("Opción inválida. Intente de nuevo")
        print("Regresando al menu...")
        time.sleep(3)
        os.system("cls")        

