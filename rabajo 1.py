#Variables
#inputs
nombre_producto1 = input("Ingrese el nombre del producto 1: ")
precio_producto1 = float(input("Ingrese el precio del producto 1: "))
descuento_producto1 = input("Producto tiene descuento? (Y/N): ").strip().lower()

#decisiones
if (precio_producto1 < 0):
    print("ERROR: El precio del producto no puede ser menor o igual a 0")
else:
    cantidad_producto1 = input("Ingrese la cantidad del producto 1: ")
    cantidad_producto1 = int(cantidad_producto1)
    if(cantidad_producto1 < 0):
        print("ERROR: La cantidad del producto no puede ser menor o igual a 0")
    else:
        #operadores (en este caso multiplicacion)
        total_producto1 = precio_producto1 * cantidad_producto1
        
        if descuento_producto1 == "y":
            porcentaje_descuento = float(input("Ingrese porcentaje de descuento: "))
            total_producto1 = total_producto1 - (total_producto1 * (porcentaje_descuento / 100))
        
        print(total_producto1)

        #Variables 
        nombre_producto2 = input("Ingrese el nombre del producto 2: ")
        precio_producto2 = float(input("Ingrese el precio del producto 2: "))
        descuento_producto2 = input("Producto tiene descuento? (Y/N): ").strip().lower()

        if (precio_producto2 < 0):
            print("ERROR: El precio del producto no puede ser menor o igual a 0")
        else:
            cantidad_producto2 = input("Ingrese el cantidad del producto 2: ")
            cantidad_producto2 = int(cantidad_producto2)
            if(cantidad_producto2 < 0):
                print("ERROR: La cantidad del producto no puede ser menor o igual a 0")
            else:
                #operadores (en este caso multiplicacion)
                total_producto2 = precio_producto2 * cantidad_producto2

                if descuento_producto2 == "y":
                    porcentaje_descuento = float(input("Ingrese porcentaje de descuento: "))
                    total_producto2 = total_producto2 - (total_producto2 * (porcentaje_descuento / 100))

                #Hay muchas formas de hacer las mismas operaciones
                #total_compra = (precio_producto1 * cantidad_producto1) + (precio_producto2 * cantidad_producto2)
                #total_compra = total_producto1 + (precio_producto2 * cantidad_producto2)
                total_compra = total_producto1 + total_producto2

                #output
                #print(...): esto es una instruccion que le estamos indicando al programa
                print(f"El total de la compra es: {total_compra}")

                clienteVip = input("El Cliente es vip VIP (Y/N): ").lower().strip()

                if clienteVip == "y":
                    numerocuotas = int(input("A cuantas cuotas desea pagar?"))
                    print(f"Cada cuota tendra un valor de {total_compra/numerocuotas}")

                numerorifa = 29
                ganadorrifa = int(input("Ingrese un numeor del 1 al 500"))

                if ganadorrifa == 29:
                    print(
                        f"Felicidades, ha ganado un 90% de descuento en la compra final! "
                        f"El valor a pagar será de {total_compra * 0.10} "
                        f"Total ahorrado {total_compra * 0.90}"
                    )
                else:
                    print("gracias por intentarlo")
