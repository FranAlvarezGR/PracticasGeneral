import fun as fc


listEs = {}
select = ""
while select != "7":
        select = fc.menu()
        if select == "1":
            #Ingresar estudiantes
            print()
            listEs = fc.ingresarEst(listEs)
        elif select == "2":
            fc.lookEstu(listEs)
        elif select == "3":
            fc.Aprobados(listEs)
        elif select == "4":
            listEs = fc.Reprobados(listEs)
        elif select == "5":
            name = input("ingrese nombre: ")
            fc.killName(name,listEs)
        elif select == "6":
            fc.KillRepro(listEs)
        elif select == "7":
            print("patito tiene que irse")
        else:
            print("Ingrese una opcion valida!!")