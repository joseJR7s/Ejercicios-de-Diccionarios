
numeros = []

for x in range(5):
 while True:
    try:
        usuario=int(input(f"Ingrese un numero {x+1}: "))
        if usuario>0:
            numeros.append(usuario)   
            break    
    except ValueError:
        print("Error! debe ingresar un número entero")

print(f"Lista: {numeros}")
suma_total = sum(numeros)
print(f"Suma: {suma_total}")

promedio = suma_total / len(numeros)
print(f"Promedio: {promedio}")


