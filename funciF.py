#lafunciondelafuncion


def menu():
        print
        ("""
        ========== MENÚ PRINCIPAL ==========
        1. Agregar videojuego
        2. Buscar videojuego
        3. Eliminar videojuego
        4. Actualizar disponibilidad
        5. Mostrar videojuegos
        6. Salir
        ===================================
        """)
        select = input("Ingrese la opcion a seleccionar: ")
        return select


def addGame():
    finA = False
    while finA == False:
        try:

            newG = input("ingrese el nombre del juego: ")
        except:
            print("Nombre no valido!!")
        else:
            print("")
            try:
                year = int(input("Ingrese el año de publicacion"))
            except:
                print("Debe ingresar un N°")
            else:
                if 1970 >= year:
                    print("El año no puede ser menor a 1970!")
                else:
                    print("")
                    try: 
                        price = int(input("Dele valor a esa vaina: "))
                    except:
                        print("debe ingresar un valor numerico")
                        if price <= 0:
                            print("El valor del producto no puede ser menor a 0!!!")
                    else:
                        game = { 
                                "Juego" : (newG),
                                "anho" : (year),
                                "precio" : (price),
                                "Disponibilidad" : False
                                } 
                        finA = True
                        return game


def search(z):
    search = input("Ingrese el nombre del juego que desea buscar: ")
    for x in range(len(z)):
         return x

