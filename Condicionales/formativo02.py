#importo librería para obtener aleatorio
from random import randint
#solicito los números al usuario
n1 = int(input('Ingrese edad mínima: '))
n2 = int(input('Ingrese edad máxima: '))

if n1 < n2:
    #obtener edad aleatoria
    edadAleatoria = randint(n1,n2)
    #hago ajuste
    edadAjustada = (edadAleatoria // 4) * 4
    #Nos aseguramos que la edad ajustada está en el rango
    if edadAjustada < n1:
        edadAjustada = n1
    #intento 1
    edad1 = int(input('Adivine edad: '))
    if edad1 == edadAjustada:
        print('Felicitaciones, Adivinaste en el 1er Intento.')
    else:
        print('Fallaste !!')
        #voy con las pistas del intento 1
        if edad1 > edadAjustada:
            print('La edad buscada es menor.')
        else:
            print('La edad buscada es mayor.')
        #intento 2
        edad2 = int(input('Adivine edad: '))
        if edad2 == edadAjustada:
            print('Felicitaciones, Adivinaste en el 2do Intento.')
        else:
            print('Fallaste !!')
            #voy con las pistas del intento
            if edad2 > edadAjustada:
                print('La edad buscada es menor.')
            else:
                print('La edad buscada es mayor.')
            #segunda pista #así es con valor absoluto-->> abs(edad2 - edadAjustada)
            #distancia del primer intento
            if edad1 > edadAjustada:
                distancia1 = edad1 - edadAjustada 
            else:
                distancia1 = edadAjustada - edad1
            #distancia del segundo intento
            if edad2 > edadAjustada:
                distancia2 = edad2 - edadAjustada 
            else:
                distancia2 = edadAjustada - edad2
            #verifico la pista
            if distancia1 < distancia2:
                print('El intento mas cercano fue el primero.')
            else:
                print('El intento mas cercano fue el segundo.')
            #intento 3
            edad3 = int(input('Adivine edad: '))
            if edad3 == edadAjustada:
                print('Felicitaciones, Adivinaste en el 3er Intento.')
            else:
                print(f'Fallaste!!. La edad era {edadAjustada}.')                 
else:
    print('Edad mínima NO puede ser mayor a edad máxima!!')