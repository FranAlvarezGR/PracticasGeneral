import funciF as f
ListG = []

finM = False
finA = False
while finM == False:
    select = f.menu()
    
    if select == "1":
        game = f.addGame()
        ListG.append(game)
    elif select == "2":
        for game in ListG:
         print ("====================")
         for key, value in game.items():
            print(f"{key} : {value}")

    elif select == "3":
       selec = f.search(ListG)
       if selec == -1:
          print("Directorio no encontrado!!")
       else:
          print(f"directorio encontrado en la posicion: {selec}")
       


