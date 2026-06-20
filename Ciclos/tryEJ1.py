code = ""

codeT = False
valid = False
canF = 0
totalP = 0
totalC = 0
pesoT = 0
paquetsP = 0
paquetsL = 0
try:
    canPaquets = int(input("Ingrese cantidad de paquetes a recibir: "))
    if canPaquets <= 0:
        print("¡Cantidad inválida! Ingresa un entero positivo para continuar.")
except:
    print("El valor inicial debe ser un numero")
else:

    while canF < canPaquets:
        try:
            code = input("ingrese codigo de verficacion ")
        except:
            print("Ingrese un codigo Valido!!")
        else:
        
        
            if len(code) != 8:
                print("el codigo debe ser de 8 caracteres!")
            else:
                espacio = False

                for aux in code:
                    if aux == " ":
                        espacio = True
                        
                    if espacio == True:
                            print("el codigo no debe tener espacios!!")
                    else:
                        if code [0] == "C" and code [1] == "H" and code [2] == "I":
                         print("Codigo valido!")
                         try:
                                paquet = int(input(f"Ingrese el peso del paquete N° {canF+1}: "))
                                if paquet <= 0:
                                    print("El peso debe ser mayor a cero!")
                         except ValueError:
                             print("Se esperaba un N°!")
                         else:
                                pesoT += paquet
                                if paquet <= 5000:
                                 paquetsL += 1
                                 canF += 1
                                 code = " "
                                elif paquet > 5000:
                                 paquetsP += 1 
                                 canF += 1
                                 code = " "


print("Cantidad de paquetes Pesados: ", paquetsP)
print("Cantidad de paquetes Livianos: ",paquetsL)
print("Promedio de peso por paquete: ",pesoT/canPaquets)