from random import randint

age1 = int(input("ingrese primera edad "))
age2 = int(input("ingrese segunda edad "))

if age1 > age2:
    print("ERROR INGRESE VALORES VALIDOS")
else:

    edadF = randint(age1,age2)
    ajusted = (edadF//4)*4
    if ajusted < age1:
        ajusted = age1
    else:

        try1 = int(input("ingrese una edad aleatoria: "))

        if try1 == ajusted:
            print("Winer")
        elif try1 != ajusted:
            print("L")
            if try1 != ajusted and try1 > ajusted:
                print("La edad buscada es menor")
            elif try1 != ajusted and try1 < ajusted:
                print("La edad buscada es mayor")

            try2 = int(input("ingrese otra edad aleatoria: "))
            if try2 == ajusted:
                print("winner")
            else:
                print("L")
                if age1 > ajusted:
                  dist = age1 - ajusted
                else:
                    dist = ajusted - age1

                    if age2 > ajusted:
                        dist2 = age2 - ajusted
                    else:
                        dist2 = ajusted - age2
                        if dist > dist2:
                            print("El intento mas cercano fue el primero")
                        else:
                            print("El intento mas cercano fue el segundo")

                            try3 = int(input("ingrese otra edad aleatoria: "))
                            if try3 == ajusted:
                                print("Winner")
                            else:
                                print(f"fallaste! {ajusted}")

                

                            
                        


                    
                
 
                







