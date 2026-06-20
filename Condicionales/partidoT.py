'''Un partido de tenis se divide en sets.
Para ganar un set, un jugador debe ganar 6 juegos, pero además debe haber ganado por lo menos
dos juegos más que su rival.
Si el set está empatado a 5 juegos, el ganador es el primero que llegue a 7.
Si el set está empatado a 6juegos, el set se define en un último juego, en cuyo caso el resultado
final es 7-6.'''

play1 =int(input("cuantos puntos tiene el jugador A? "))
play2 =int(input("cuantos puntos tiene el jugador B? "))

if  (0 > play1) or (0 > play2) or (play1 > 7) or (play2 > 7):
    print ("ERROR ingrese valores reales en ambos puntos")
else:
    if play1 ==5 and play2 == 5 :
        print("Partido empatado el primero en llegar a 7 puntos gana")
    elif play1 == 5 and play2 == 4 or  play1 == 6 and play2 == 5:
        print("Set de partido, jugador A necesita 1 set mas para ganar")
    elif play1 == 4 and play2 == 5 or play1 == 5 and play2 == 6:
        print("Set de partido, jugador B necesita 1 set mas para ganar")
    elif(play1 == 7 and play2 <=4) or (play1 <= 4 and play2 == 7):
        print("partido invalido")
    elif play1 < play2 < 6 :
        print("el jugador A esta ganando")
    elif play1 == 6 and play2 <= 4:
        print("el jugador A gano la partida")
    elif play1 <= 4 and play2 == 6:
        print("el jugador B gano la partida")
    elif play1 ==7 and play2 ==5:
        print ("el jugador A gano la partida")
    elif play1 ==5 and play2 ==7:
        print ("el jugador B gano la partida")
    elif play1 ==5 and play2 <=3:
        print ("jugador A gano la partida")
    elif play2 ==5 and play1 <=3:
        print ("jugador B gano la partida")


print(f"puntos registrados del partido {play1} - {play2}" )
