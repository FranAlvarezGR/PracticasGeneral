'''Membresia mensual 20k | suplemento deportivo 12k
'''
menS = 20000
supl = 12000

cantE = int(input("cuantos entrenamientos realizo en el mes? "))
mem = input("Tiene una membresia VIP?(S/N) ").upper()
if cantE <= 0 :
    print ("ERROR ingrese valores validos")
else:
    if cantE < 8 and mem == "S":
        total = menS
        totalM = supl-(supl*0.12)
    elif cantE < 8 and mem == "N":
        total = menS
        totalM = supl
    elif 8 <= cantE >=12 and mem == "S":
        total = menS-(menS*0.3)
        desc = 0.12+0.05
        totalM = supl-(supl*desc)
    elif 8 <= cantE < 18 and mem == "S":
        total = menS-(menS*0.15)
        totalM = (supl * 0.12)+supl 
    elif 8 <= cantE < 18 and mem == "N":
        total = menS-(menS*0.1)
        totalM =supl
    elif cantE >= 18 and mem == "S":
        total = menS-(menS*0.3)
        desc = 0.12+0.05
        totalM = supl-(supl*desc)
    elif cantE >= 18 and mem == "N":
        total = menS-(menS*0.2)
        totalM = supl

round(total)
round(totalM)

print ("su total a pagar es de:", total,totalM)