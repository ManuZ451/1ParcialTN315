codigos = ["101", "102", "103"]
nombres = ["Leche", "Pan", "Arroz"]
precios = [2500, 1800, 3200]
stocks = [10, 20, 5]


def main ():
    while True:
        print ("==============================")
        print ("SUPERMERCADO PYTHON MARKET")
        print ("==============================")
        print ("1. Cargar producto")
        print ("2. Mostrar productos")
        print ("3. Buscar productos por codigo")
        print ("4. Ordenar productos por precio")
        print ("5. Mostrar producto con menor stock")
        print ("6. Calcular valor total del inventario")
        print ("7. Salir")
        
        opcion = input ("Ingrese una opcion: ")

        if opcion.isdigit ():
            opcion = int (opcion)
        else:
            print ("Opcion no valida")

        print (opcion)

        match opcion:
            case 1:
                codigo = input ("Ingrese el codigo del producto: ")
                while codigo in codigos:
                    print ("El codigo ya existe, ingrese otro codigo")
                    codigo = input ("Ingrese el codigo del producto: ")

                nombre = input ("Ingrese el nombre del producto: ")
                while nombre.strip() == "":
                    print ("El nombre no puede estar vacio, ingrese un nombre valido")
                    nombre = input ("Ingrese el nombre del producto: ")
                
                precio = input ("Ingrese el precio del producto: ")
                while precio.isdigit() == False:
                    print ("El precio debe ser un numero, ingrese un precio valido")
                    precio = input ("Ingrese el precio del producto: ")
                precio = float(precio)
                while precio <= 0:
                    print ("El precio debe ser mayor a 0, ingrese un precio valido")
                    precio = input ("Ingrese el precio del producto: ")
                    while precio.isdigit() == False:
                        print ("El precio debe ser un numero, ingrese un precio valido")
                        precio = input ("Ingrese el precio del producto: ")
                    precio = float(precio)

                stock = input ("Ingrese el stock del producto: ")
                while stock.isdigit() == False:
                    print ("El stock debe ser un numero, ingrese un stock valido")
                    stock = input ("Ingrese el stock del producto: ")
                stock = int(stock)
                while stock < 0:
                    print ("El stock no puede ser negativo, ingrese un stock valido")
                    stock = input ("Ingrese el stock del producto: ")
                    while stock.isdigit() == False:
                        print ("El stock debe ser un numero, ingrese un stock valido")
                        stock = input ("Ingrese el stock del producto: ")
                    stock = int(stock)

                codigos.append (codigo)
                nombres.append (nombre)
                precios.append (precio)
                stocks.append (stock)

                print ("Producto cargado exitosamente")
            case 2:
                if len(codigos) == 0:
                    print ("No hay productos cargados")
                else: 
                    print ("Productos")
                    for i in range (len(codigos)):
                        print (f"Codigo: {codigos[i]}\nNombre: {nombres[i]}\nPrecio: {precios[i]}\nStock: {stocks[i]}")
                        print ("------------------------------")
            case 3:
                if len (codigos) == 0:
                    print ("No hay productos cargados")
                else:
                    producto_buscado = input ("Ingrese el codigo del producto: ")
                    encontrado = False
                    for i in range (len(codigos)):
                        if codigos [i] == producto_buscado:
                            print ("Producto encontrado")
                            print (f"Codigo: {codigos[i]}\nNombre: {nombres[i]}\nPrecio: {precios[i]}\nStock: {stocks[i]}")
                            encontrado = True
                            break
                    if encontrado == False:
                        print ("Producto no encontrado")
            case 4:
                if len (codigos) == 0:
                    print ("No hay productos cargados")
                else:
                    n = len (codigos)
                    for i in range (n - 1):
                        for j in range (n - 1 - i):
                            if precios [j] > precios [j + 1]:
                                precios [j], precios [j + 1] = precios [j + 1], precios [j]
                                codigos [j], codigos [j + 1] = codigos [j + 1], codigos [j]
                                nombres [j], nombres [j + 1] = nombres [j + 1], nombres [j]
                                stocks [j], stocks [j + 1] = stocks [j + 1], stocks [j]
                    print ("Productos ordenados por precio")
                    for i in range (len(codigos)):
                        print (f"Codigo: {codigos[i]}\nNombre: {nombres[i]}\nPrecio: {precios[i]}\nStock: {stocks[i]}")
                        print ("------------------------------")
            case 5:
                if len (codigos) == 0:
                    print ("No hay productos cargados")
                else:
                    menor_stock = 0
                    for i in range (1, len(stocks)):
                        if stocks [i] < menor_stock:
                            menor_stock = i
                    print ("Producto con menor stock")
                    print (f"Codigo: {codigos[i]}\nNombre: {nombres[i]}\nPrecio: {precios[i]}\nStock: {stocks[i]}")
            case 6:
                if len (codigos) == 0:
                    print ("No hay productos cargados")
                else:
                    valor_total = 0
                    for i in range (len(codigos)):
                        valor_pruducto = precios [i] * stocks [i]
                        valor_total += valor_pruducto
                    print (f"El valor total del inventario es: {valor_total}")
            case 7:
                print ("Gracias por usar el programa")
                break
            case _:
                print ("Opcion no valida")
main ()

