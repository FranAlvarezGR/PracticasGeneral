# Ingrese números enteros positivos hasta que el usuario no quiera ingresar mas, súmelos
# y muestre el resultado de la suma

fin = True
numf = 0
while fin == True:
    try:
        num = int(input("Ingrese un N° positivo" ))
        if num < 0:
            print("N° POSITIVO CARAJO")
        else:
         numf += num

         sig = input("Desea continuar? (S/N)" )
         if sig == "S":
            fin = True
         elif sig == "N":
            fin = False
    except:
        print("Ingresa un N° ps baboso")



print(f"total = {numf}")
