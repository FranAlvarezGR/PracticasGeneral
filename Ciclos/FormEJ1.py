"""Desarrolle un programa en Python que administre el ingreso de paquetes listos para
despacho en un Centro de Distribución Courier. El programa debe asegurar la integridad
de la información mediante el control de excepciones """

code = ""

codeT = False
valid = False

totalP = 0
totalC = 0

try:
    canPaquets = int(input("Ingrese cantidad de paquetes a recibir: "))
    if canPaquets <= 0:
        print("¡Cantidad inválida! Ingresa un entero positivo para continuar.")
except:
    print("El valor inicial debe ser un numero")
else:
    while valid ==  False:
        try:
            code = input("Ingrese el codigo de verificacion: ")
        except:
            print("Ingrese un codigo valido!")

        if len(code) != 8:
            print("El codigo debe ser de 8 caracteres!!")

        else:
            espacio = False
            for aux in code:
                if aux == " ":
                    espacio = True

            if espacio == True:
             print("El codigo no debe tener espacio!!")

            else:
                if code [0] == "C" and code [1] == "H" and code [2] == "I":
                    print("Codigo ingresado con exito!")
                    valid = True
                else:
                    print("El codigo debe iniciar con CHI ")

    while totalP < canPaquets:
        try:
            paquet = int(input(f"mencione el peso del paquete N° {totalP+1}"))
            if paquet < 0:
                print("Error de Pesaje! Ingresa un entero positivo para los gramos.")
        except ValueError:
            print("Error de Pesaje! Ingresa un entero positivo para los gramos.")
        else:
            if paquet > 5000:
                cargaP += 1
                totalC += paquet
            elif paquet <= 5000:
                cargaL += 1
                totalC += paquet

promT = totalC/canPaquets
print(f"Total de Cargas Pesadas: {cargaP}")
print(f"Total de cargas Ligeras: {cargaL}")
print(f"Peso pronedio por paquete: {promT}")