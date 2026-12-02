#Rosby Estiven Murillo Rincón
#Fundamentos de programación 
#Código 213022B - Grupo 2204 
#Autoría propia.

#Sección de títulos.
print("*Sistema de caja - Restaurante UNAD*")

#Definición de listas y categorías con matriz:
print("\nNuestro menú:")
menu = [
    ["Patacón con suero costeño", "Entrada", 7500],
    ["Papas a la francesa con chicharrón", "Entrada", 5200],
    ["Aborrajado ligero", "Entrada", 4800],
    ["Taquitos rancheros", "Entrada", 4500],
    ["Huevo revuelto especiado", "Entrada", 3100],
    ["Bandeja paisa", "Plato fuerte", 22000],
    ["Cachama en base de arroz", "Plato fuerte", 26000],
    ["Filete wagyu con base de almidón", "Plato fuerte", 38000],
    ["Filete de cerdo en salsa agridulce", "Plato fuerte", 15000],
    ["Pechuga salteada con verduras", "Plato fuerte", 12000],
    ["Limonada de casa", "Bebida", 6000],
    ["Coca Cola", "Bebida", 4300],
    ["Cerezada", "Bebida", 5500],
    ["Mojito", "Bebida", 10000],
    ["Vino (Tinto o blanco)", "Bebida", 24000],
    ["Costillitas x 3", "Adicional", 7000],
    ["Yuca frita x 5", "Adicional", 3200],
    ["Nuggets pollo x 5", "Adicional", 3900],
    ["Platano maduro x 4", "Adicional", 2500],
    ["Arepa frita x 2", "Adicional", 2000]
]

#Mostrar el menú con formato de lista numerada.
for i in range(len(menu)):
    print(f"{i + 1} - {menu[i][0]} - {menu[i][1]} ${menu[i][2]}")

#Función de descuento.
def calcular_precio_final(categoria, precio_base):
    descuento = 0.15
    if (categoria == "Bebida" or categoria == "Adicional") and (5000 <= precio_base <= 10000):
        return precio_base * (1 - descuento)
    return precio_base

#Solicitar código de etiqueta con blindaje while.
while True:
    while True:
        try:
            Producto = int(input("\nIngrese el código de la opción deseada: "))
            if Producto >= 1 and Producto <= 20: 
                fila = menu[Producto - 1]    
                nombre = fila[0]               
                categoria = fila[1]            
                precio_base = fila[2]           
                break
            print("Error: El código del producto elegido debe estar entre 1 y 20.")
        except ValueError:
            print("Error: Ingrese un valor numérico entero válido.\n") 

    precio_final = calcular_precio_final(categoria, precio_base)
    ahorro = precio_base - precio_final

#Impresión del resumen de producto:
    print("\n--- RESUMEN DEL PRODUCTO ---")
    print(f"Producto:    {nombre}")
    print(f"Categoría:   {categoria}")
    print(f"Precio base: ${precio_base}")
    print(f"Precio final: ${precio_final:.0f}")

    if ahorro > 0:
        print(f"Descuento (15%): -${ahorro:.0f}")
    else:
        print("Descuento:       No aplica")
    print(f"Precio final:    ${precio_final:.0f}")

#Bucle de devolución para revisar otro producto:
    while True:
        try:
            opcion = int(input("\n¿Desea revisar otro producto? (1: sí, 0: no): "))
            if opcion == 0 or opcion == 1:
                break
            print("Error: Solo se permite 1 o 0.")
        except ValueError:
            print("Error: Ingrese solo números enteros (1 o 0).")    
    if opcion == 0:
        break

#Mensaje de cierre.
print("\n¡Gracias por usar el sistema de caja del Restaurante UNAD!")
