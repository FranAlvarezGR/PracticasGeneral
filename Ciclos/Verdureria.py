"""Construir un sistema para una verdulería con el siguiente menú:
1.-Comprar
2.- Pagar
3.- Salir
Al comprar debería mostrar el siguiente listado de opciones:
a.- Papas 3 kilos a $2000
b.- El kilo de naranjas a $1000
c.- Limón a $1000
Si el usuario elige papas debería agregar al total 2000 lo mismo con naranja y su precio
correspondiente repitiendo lo mismo para limón
Al pagar :
Deberá mostrar el total obtenido y preguntar al cliente con cuanto desea pagar en este caso
el usuario no podrá ingresar un valor menor al total obtenido, si ingresa un valor mayor debe
indicar cuanto será su vuelto.
Para la opción Salir Genera un mensaje de despedida """

papas = 2000
naranjas = 1000
lemon = 1000

totalP = 0
totalN = 0
totalL = 0

menu = False
finC = False
finP = False

while menu == False:
    print("""
    1)Comprar
    2) Pagar
    3) Salir""")
    try:
        select = int(input("Seleccione una opcion "))
        if 0 >= select or select >= 4:
            print("ERROR selecciones una opcion real ")
    except: 
        print("Ingrese una respuesta valida!! ")
        
    if select == 1:
        finC = False
        while finC == False:
            try:
                print(
                """
                a.- Papas 3 kilos a $2000
                b.- El kilo de naranjas a $1000
                c.- Limón a $1000""")
                buy = input("seleccione la opcion que desea comprar ").upper()
            except:
                print("Ingrese una respuesta valida!! ")
            if buy == "A":
                totalP += papas
                finC = True
            elif buy == "B":
                totalN += naranjas
                finC = True
            elif buy == "C":
                totalL += lemon
                finC = True
            else:
                print("Ingrese una respuesta valida")
    elif select == 2:
        while finP == False:
            totalBuy = totalL+totalN+totalP
            try:
                print(f"""Total a pagar: {totalBuy}""")
                pago = int(input("Inserte pago aqui: "))
            except:
                print("Ingrese valores validos!!")
            if pago == totalBuy:
                print("Gracias por su compra!")
                finP = True
            elif pago > totalBuy:
                vuelto = pago - totalBuy
                print(f"Su vuelto es de: {vuelto}")
                finP = True
            elif pago < totalBuy:
                print("Le falta todavia para pagar!!!")
    elif select == 3:
        if finP == False and finC == True:
            print("No puede irse sin pagar!!")
        elif finP == False and finC == False:
            menu = True
            print("Hasta luego!")



          

