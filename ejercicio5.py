numeros = []

for x in range(8):
  while True:
    try:
        usuario=int(input(f"Ingrese un numero {x+1}: "))
        if usuario>0:
            numeros.append(usuario)   
            break    
    except ValueError:
        print("Error! debe ingresar un número entero")

mayor = numeros[0]
menor = numeros[0]   

for num in numeros:
   if num > mayor:
      mayor=num
   if num < menor:
      menor = num 

print("\n___RESULTADOS___")
print(f"Número mayor: {mayor}")
print(f"Número menor: {menor}")
print(f"Cantidad de elementos: {len(numeros)}")       