"""
=== MENÚ DE CONTROL DE DESPACHOS ===
1. Consultar capacidad disponible
2. Cargar pedido al vehículo
3. Entregar pedido (Liberar peso)
4. Reporte de ingresos del día
5. Salir del sistema"""

finMenu = False
conFin = False
carFin = False
entFin = False
repFin = False

carga = 0
cargaMax = 250
baseK = 3500
valF = 0
pesoF = 0
cantP = 0

print("¡Bienvenido al Sistema de Despacho Delivery Express!")

while finMenu == False:
    print("""
    === MENÚ DE CONTROL DE DESPACHOS ===
    1. Consultar capacidad disponible
    2. Cargar pedido al vehículo
    3. Entregar pedido (Liberar peso)
    4. Reporte de ingresos del día
    5. Salir del sistema
    """)
    try:
        select = int(input("Seleccione una opcion del menu " ))
        if 0 >= select or select >= 6:
         print("Seleccione una opcion que este en el rango!!")
    except:
        print("Ingrese una respuesta valida!!")

    if select == 1:
       conFin = False
       while conFin == False:
        print(f"El peso maximo posible en el furgon es de: {cargaMax}(Kg)")
        print(f"Kilos actuales del furgon: {carga}(Kg) ")
        exitCon = input("Desea salir de la seccion? (S/N)").upper()
        if exitCon == "S":
            conFin = True
            select = 0
        elif exitCon == "N":
           print(" ")
    elif select == 2:
        carFin = False
        while carFin == False:
           #sd
           try:
             Nped = int(input("Ingrese el peso del nuevo paquete: "))
             if Nped <= 0:
                 print("Ingrese un peso valido para el paquete!!(no negativos pls)")
           except:
              print("El paquete debe tener un peso en valor numerico!!")
           else:
              carga += Nped
              if carga > cargaMax:
                 print("No puede exceder el peso maximo!(250Kg)")
                 carga -= Nped
              elif carga <= cargaMax:
                 print("pedido recibido")
                 cantP += 1
                 print("""
                    === Menu de prioridad del pedido ===
                    1) Normal
                    2) Express
                    """)
                 try:
                    
                    prio = int(input("seleccione una opcion: "))
                    if prio == 1:
                     valF = Nped*baseK
                     carFin = True
                     select = 0
                    elif prio == 2:
                       valI = (Nped*baseK)
                       valKN = valI*0.2
                       valF = valKN+valI 
                       round(valF)
                       carFin = True
                       select = 0
                    else:
                       print("El pedido no puede tener otra opcion que no sea 1 o 2!!")
                 except:
                    print("Ingrese una respuesta valida")
    elif select == 3:
       entFin = False
       while entFin == False:
          
         try:
               print(f"Peso actual: {carga}")
               ent = int(input("ingrese el peso a liberar"))   
         except:
               print("valore validos")
            
         if ent < 0:
                  print("El peso a liberar debe ser mayor a 0")
         elif ent > carga:
               print("El peso proporcionado no debe ser mayor a la carga actual!!")
         elif ent <= carga:
               carga = carga - ent
               if carga < 0:
                  print("RESULTADO ERRONEO ingrese de nuevo un peso valido")
                  carga += ent
               else:
                  print("Pedido entregado!")
                  entFin = True
                  select = 0
    elif select == 4:
       while repFin == False:
         print(f"Total recaudado: {valF}")
         print(f"cantidad de pedidos recibidos: {cantP}")
         try:

            exitR = input("Desea salir? (S/N) ").upper()
            if exitR == "S":
               repFin = True
               select = 0
            elif exitR == "N":
               print(" ")
         except:
            print("ingrese una respuesta valida!!")
    elif select == 5:
       print("Gracias por utilizar nuestro software de logística,buen viaje.")
       finMenu = True


         

          