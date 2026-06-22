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


def ValN(tipe,msg,msgEr,msgEx,nMin,nMax):
    validN = False
    while validN == False:
        try:
            num = tipe(input(msg))
        except:
            print(msgEx)
        else:
            if nMin < num <= nMax:
                validN = True
                return num
            else:
                print(msgEr)
    
def addG():
        finA = False
        game ={}
        while finA == False:
            try:
                newG = input("ingrese el nombre del juego: ")
            except:
                print("Nombre no valido!!")
                if len(newG) == 0:
                    print("Debe ingresar un Nombre!!")
            else:
                year = ValN(int,"ingrese el año de publicacion: ","fuera de rango","ERROR debe ingresar un N°",1970,2027)
                valor= ValN(int,"ingrese el precio del producto: ","fuera de rango!!","ERROR debe ingresar un N°",0,150000)
                game = {"Juego": newG,
                        "anho":year,
                        "precio":valor,
                        "Disponibilidad":False}
                finA = True
                ListG.append(game)
                return ListG
                

def search(ListG,name):
    valid = False
    if len(ListG) != 0:
        valid = True
        
        for x in range(len(ListG)):
            if ListG[x]["Juego"] == name:
                print(f"precio del producto: ${ListG[x]["precio"]}")
                return x
    if valid == False:
        print("No hay directorios actualmente")
        return

def KillG(ListG,name):
    valid = False
    pos = -1
    if len(ListG) != 0:
        valid = True
        
        for x in range(len(ListG)):
            if ListG[x]["Juego"] == name:
                pos = x    
        if pos != -1:
            ListG.pop(pos)
            print("Juego Eliminado!")
        else:
            print("Videojuego no localizado")
            return ListG
    if valid == False:
        print("No hay directorios actualmente")
        return
    
def actDis(ListG):
    if len(ListG) == 0:
        print("No hay videojuegos actualmente")
        return
    for x in range(len(ListG)):
        if ListG[x]["anho"] >= 2018:
            ListG [x]["disponibilidad"] = True
        else:
            print("")
    return ListG
def ShowV(ListG):
    if len(ListG) == 0:
        print("No existen juegos registrados actualmente")
        return
    
    for game in ListG:
        print ("====================")
    for key, value in game.items():
        print(f"{key} : {value}")

finM = False
ListG =[]
while finM == False:
    print("""
    ========== MENÚ PRINCIPAL ==========
    1. Agregar videojuego
    2. Buscar videojuego
    3. Eliminar videojuego
    4. Actualizar disponibilidad
    5. Mostrar videojuegos
    6. Salir
    ===================================
    """)
    select = menu()
    if select == "1":
        ListG = addG()
    elif select == "2":
        search(ListG,input("Seleccione juego a buscar: "))
    elif select == "3":
        ListG = KillG(ListG, input("Seleccione juego a borrar: "))
    elif select == "4":
        ListG == actDis(ListG)
    elif select == "5":
        ShowV(ListG)
    elif select =="6":
        print("sayonara")
        finM == True
    else:
        print("Opcion no valida!")