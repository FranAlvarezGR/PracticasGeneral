# Ingrese números enteros positivos hasta que el usuario no quiera ingresar mas, súmelos
# y muestre el resultado de la suma



fin = True
numF = 0
finish = "S"

while fin == True :
    try:
        num = int(input("ingrese un numero POSITIVO "))
        if num < 0:
            print("NUMERO POSITIVO MRD")
    
        else:
            numF += num
            validFin = False
            while validFin == False:
               
                finish = input("Desea seguir sumando numeros? (S/N)").upper()
                if finish == "N":
                 fin = False
                 validFin = True
                elif finish == "S":
                 fin = True
                 validFin = True
                else:
                 print("debe ingresar un S o N")
                 validFin == False
    except:
       print("Debe ingresar un número válido")
            
            
print(f"total = {numF}")