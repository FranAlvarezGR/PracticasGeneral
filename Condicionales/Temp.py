from random import randint

print("Ingrese valores minimos y maximos de temperatura para adivinar")
temp1 = int(input("ingrese primera temperatura "))
temp2 = int(input("ingrese segunda temperatura "))

if temp1 > temp2:
    print("ERROR INGRESE VALORES VALIDOS")
else:
    temT = randint(temp1,temp2)
    ajusT = (temT//5)*5
    if ajusT > temp1:
        ajusT = temp1

        try1 = int(input("ingrese una temperatura "))
        if try1 == ajusT:
            print("Felicidades lo lograste!")
        elif try1 != ajusT and try1 < ajusT:
         print("Fallaste!")
         print("La temperatura buscada es menor")
        elif try1 != ajusT and try1 > ajusT:
         print("Fallaste!")
         print("La temperatura buscada es mayor")

        try2 = int(input("Ingrese otra temperatura "))
        if try2 == ajusT:
         print("Felicidades lo lograste al 2do intento!")
        else:
            print("Fallaste!")
            dist = try1 - ajusT
            dist2 = try2 - ajusT
            if dist < dist2:
                print("Estuviste mas cerca de adivinar en el primer intento")
            elif dist2 > dist:
                print("Estuviste mas cerca de adivinar en el segundo intento")
                
            try3 = int(input("Ingrese otra temperatura "))

            if try3 == ajusT:
             print("Felicidades lo lograste al 3r intento!")
            else:
             print(f"Fallaste! la temperatura era{ajusT} ")
