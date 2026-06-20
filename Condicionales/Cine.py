"""

Una simulación del sistema comienza con consultar al cliente si pertenece a DUOC(estudiante o funcionario), el cliente muestra
la placa o identificación (en caso de tener) por lo que el vendedor registra en el sistema True o False (Pertenece, no pertenece) descuento es de 30% en entradas.
Luego le consulta que entrada desea: Las posibles entradas son 
• Estreno → $4.800
• Normal → $2.900
El cliente al seleccionar una, también debe indicar la cantidad que desea, luego el sistema le consultará si desea agregar palomitas
de maíz a su pedido, si la respuesta es “si”, entonces el sistema muestra las siguientes promociones:
• Palomitas Pequeña → $2.500
• Palomitas Mediana → $4.500
• Palomitas Grande → $7.800
Una vez que ingresa el tipo, también debe seleccionar la cantidad. Finalmente, se le consulta si desea agregar bebidas al
sistema de la misma forma:
• Bebida Pequeña → $1.000
• Bebida Mediana → $1.250
• Bebida Grande → $2.000
El sistema deberá mostrar el total a pagar por el cliente, solicitar el efectivo e indicar el vuelto necesario para el cliente.
Adicionalmente el sistema hará un descuento automático si el cliente pertenece a DUOC, el descuento es de 30% y sólo se aplica a las entradas
compradas (no a las Palomitas ni Bebidas)"""

userDuoc = False
entryE = 4800
entryN = 2900

#MENU PALOMITAS
paP = 2500
paM = 4500
paG = 7800
#MENU BEBIDAS
beP = 1000
beM = 1250
beG = 2000


resp = input("Es usted parte de DUOCUC?(s/n) ").upper()

print("1)Estreno -> $4800")
print("2)Normal -> $2900")
entry = int(input("Cual entrada desea para esta ocasion? "))


cantE = input("Cuantas entradas quiere? ")
if cantE == 1:
    totalE = cantE
elif cantE > 1 and resp == 1:
    totalE = cantE* entryE  
elif cantE > 1 and resp == 2:
    totalE = cantE* entryN
elif cantE < 1 or entry< 1 or entry > 2:
    print("ERROR ingrese valores validos") 

    
if resp == "S":
    userDuoc = True
    
    pops = input("Desea agregar palomitas a su pedido?(s/n) ").upper()
    if pops == "S":
        print("" \
        """
        1) Palomitas Pequeña → $2.500
        2) Palomitas Mediana → $4.500
        3) Palomitas Grande → $7.800""")
        tipePop = int(input("Cual palomitas desea? "))
        cantP = int(input("Cuantas palomitas se va a llevar"))

        if tipePop == 1:
            totalP = paP* cantP
        elif tipePop == 2:
            totalP = paM*cantP
        elif tipePop == 3:
            totalP = paG*cantP

        bebs = input("Desea agregar bebidas a su pedido?(s/n) ").upper()
        if bebs == "S":

            print ("""
            1)Bebida Pequeña → $1.000
            2) Bebida Mediana → $1.250
            3)Bebida Grande → $2.000
            """)
        tipeBeb = int(input("Cual bebida desea? "))
        cantE = int(input("cuantas bebidas va a llevar? "))
        if tipeBeb == 1:
            totalB = beP*cantP
        elif tipeBeb == 2:
            totalB = beM*cantP
        elif tipeBeb == 3:
            totalB = beG*cantP

print(f"ira we te salio esto: {totalE} | {totalP} | {totalB}")







