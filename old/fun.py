"""
Crea un programa en python que tenga una lista de estudiantes| cada estudiante sera de un diccionario con estas claves:
"nombre"(string)
"edad" (int)
"notas" --> lista (float) con 3 notas

Ej lista estudiantes
{}
"""

def menu():
    while True:
        print("====MENU====")
        print("""
              1) Ingresar estudiante
              2) Ver estudiantes y promedios
              3) Ver aprobados
              4) Ver reprobados
              5) Eliminar estudiantes por Nombre
              6) Eliminar estudiantes reprobados
              7) Salir
             """)
        select = input("ingrese su opcion: ")
        return select

def ingresarEst(listE):
    notas = []
    
    name = input("Ingrese nombre del estudiante: ")

    edad = validarN(int,"Ingrese edad del estudiante","Edad fuera de rango","Edad debe ser un numero",15,100)
    for i in range (1,4):
        nota = validarN(float,f"ingrese nota {i}","nota fuera de rango","La nota debe ser un N°",1,7)
        notas.append(nota)
        estudiante = {"nombre ": name, "edad" : edad,"notas": notas}
        listE.append(estudiante)
        print("Estudiante agregado")
        return listE

  



def validarN(tipo,msg,msgEr,msgExc,nMin,nMax):
    while True:
        try:
            num = tipo(input(msg))
            if nMin <= num <= nMax:
                break
            else:
                print(msgEr)
        except:
            print(msgExc)
    return num

def lookEstu(ListEstudiantes):
    if len(ListEstudiantes) == 0:
        print("No existen estudiantes registrados")
        return
    else:
        for estu in ListEstudiantes:
            print(f"Nombre: {estu["nombre"]}")
            print(f"edad: {estu["edad"]}")
            
            print(f"Notas: {estu["notas"]}")
            print(f"promedio: {promedio(estu["notas"])}")



def promedio(notas):
    suma = 0
    for n in notas:
        suma += n
        return suma / 3
    
def Aprobados(lisstaE):
    print("aprobados: ")
    promedios = {promedio(estu["notas"])}
    for estu in lisstaE:
        if round(promedios,1) >= 4:
            print(f"{estu["nombre"]} -{promedios}")

def Reprobados(lisstaE):
    print("Reprobados: ")
    promedios = {promedio(estu["notas"])}
    for estu in lisstaE:
        if round(promedios,1) < 4:
            print(f"{estu["nombre"]} -{promedios}")

def KillRepro(lisstaE):
    listAprove = []
    for estu in lisstaE:
        promedios = {promedio(estu["notas"])}
        if round(promedios) >= 4:
            listAprove.append(estu)
    lisstaE.clear()
    lisstaE.extend(listAprove)
    print("reprobados eliminados")
    return lisstaE


def killName(nombre,lisstE):
    posicion = -1
    for i in range(len(lisstE)):
        if lisstE[i]["nombre"] == nombre:
            posicion = i
            return
    if posicion != -1:
        lisstE.pop(posicion)
        print("estudiante eliminado con exito")
    else:
        print("Estudiante no encontrado!!")
    return lisstE
