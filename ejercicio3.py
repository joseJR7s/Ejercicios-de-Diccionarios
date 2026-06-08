import time

inventario = {
    "Laptop": 10,
    "Mouse": 25,
    "Teclado": 15
}

for x in inventario:
   print(f"Producto: {x} - Stock: {inventario[x]}")

while True:
    try:
      producto=input("Ingrese el producto: ").title()
      
      if producto in inventario:
        cantidad=int(input("Ingrese la cantidad a vender: "))
        if cantidad <= inventario[producto]:
         inventario[producto] -= cantidad
         print("VENTA REALIZADA\n")
         print(f"Producto: {producto}")
         print(f"Cantidad adquirida: {cantidad}")
         print(f"{producto}: {inventario[producto]} unidades disponibles")
         break
        else:
         print("Error! no hay suficiente stock disponible")
         time.sleep(2)
         
      else:
       print("Error! producto desconocido")
       time.sleep(2)
   
    except ValueError:
     print("Error, debe ingresar un valor númerico")
     time.sleep(2)
   

print("INVENTARIO ACTUALIZADO\n")
for x in inventario:
   print(f"Producto: {x} - Stock: {inventario[x]}")
           





