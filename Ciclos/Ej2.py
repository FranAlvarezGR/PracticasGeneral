#Ingresar tiempo en segundos de 6 corredores
#tiempo no puede ser > o = a 0
contT = 0

while contT < 6 :
    
    r1 = float(input("Ingrese tiempo del primer recorrido en segundos: "))
    
    if r1 <= 0:
        r1 = float(input("ERROR! Ingrese tiempo del primer recorrido en segundos: "))
    else:
        contT +=1
        r2 = float(input("Ingrese tiempo del 2do recorrido en segundos: "))
        
        if r2 <= 0:
            float(input("ERROR! Ingrese tiempo del 2do recorrido en segundos: "))
        else:
             contT +=1
             r3 = float(input("Ingrese tiempo del 3r recorrido en segundos: "))
             
             if r3 <= 0:
                 float(input("ERROR! Ingrese tiempo del 3r recorrido en segundos: "))
             else:
                 contT +=1
                 r4 = float(input("Ingrese tiempo del 4to recorrido en segundos: "))
                 
                 if r4 <= 0:
                     r4 = float(input("ERROR! Ingrese tiempo del 4to recorrido en segundos: "))
                 else:
                     contT +=1
                     r5 = float(input("Ingrese tiempo del 5to recorrido en segundos: "))
                     
                     if r5 <= 0:
                         r5 = float(input("ERROR! Ingrese tiempo del 5to recorrido en segundos: "))
                     else:
                         contT +=1
                         r6 = float(input("Ingrese tiempo del 6to recorrido en segundos: "))
                         
                         if r6 <= 0:
                             r6 = float(input("ERROR! Ingrese tiempo del 6to recorrido en segundos: "))
                         else:
                             contT +=1
                         
                 
totalT = (r1+r2+r3+r4+r5+r6)/6
print("el promedio de tiempo en segundos es de: ",totalT)
