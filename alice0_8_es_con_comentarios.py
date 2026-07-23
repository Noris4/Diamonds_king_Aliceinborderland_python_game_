import time
import os
import random

opciones_de_reglas_adicionales = ["Chishiya", "Usagi", "Aguni"]
reglas_adicionales = []


def limpiar_pantalla():
    os.system("cls" if os.name == "nt" else "clear")

def tutorial():
    alice = ""
    limpiar_pantalla()
    print("los 5 jugadores elegiran un numero entre 0 y 100 en un lapso de 1 minuto")
    input()
    print("El Rey de Diamantes calculara la media aritmetica de los numeros elegidos.")
    input()
    print("Despues, el Rey de Diamantes multiplicara esta media por 0.8")
    input()
    print("El numero mas cercano al resultado final sera el ganador de la ronda")
    input()
    print("Se restara un punto a los cuatro jugadores perdedores")
    input()
    print("todos los jugadores empiezan el juego con 0 puntos")
    input()
    print("una vez que un jugador llega a -10 puntos o menos sera eliminado del juego")
    input()
    print("cada vez que un jugador es eliminado se agregara una nueva regla al azar")
    input()
    limpiar_pantalla()
    print("Reglas adicionales (se eligen al azar despues de que muere un jugador): ")
    print()
    print("Chishiya: si un jugador elige el 0 como su numero, el otro jugador ganara si elige el 100")
    print("Usagi: Si dos o mas jugadores eligen el mismo numero, cada uno perdera un punto")
    print("Aguni: acertar el numero exacto hara que los demas jugadores pierdan 2 puntos en vez de 1")
    print("")
    while alice != "alice":
        alice = input("escribe 'alice' si ya terminaste de leer las reglas ").lower()
    
def reglas_adicionales_descripcion():
    alice = ""
    print("")
    print("Chishiya: si un jugador elige el 0 como su numero, el otro jugador ganara si elige el 100")
    print("Usagi: Si dos o mas jugadores eligen el mismo numero, cada uno perdera un punto")
    print("Aguni: acertar el numero exacto hara que los demas jugadores pierdan 2 puntos en vez de 1")
    print("")
    while alice != "alice":
        alice = input("escribe 'alice' si ya terminaste de leer las reglas ").lower()

def elegir_numeros():
    limpiar_pantalla()
    jugadores = 6
    while jugadores >5 or jugadores <0:
        try:
            jugadores = int(input("Cuantos jugadores van a jugar "))
            if jugadores >5:
                print("Maximo 5 jugadores")
            if jugadores == 0 or jugadores ==1:
                if jugadores == 1:
                    print("consiguete algunos amigos, perdedor")
                exit()
        except ValueError:
            print("ingresa un valor numerico")
    #NOMBRES DE JUGADORES
    nombres = []
    for i in range(jugadores):
        nombre = input(f"INGRESA EL NOMBRE DEL JUGADOR {i+1} --> ")
        nombres.append(nombre)
    puntos = [0] * jugadores
    #CICLO DE RONDAS -- se repite mientras quede mas de un jugador con vida
    while len(nombres) > 1:
        #COMIENZO DE RONDA
        ronda = []
        input()
        for i in range(len(nombres)): #CAMBIO: len(nombres) en vez de "jugadores" fijo, para no preguntarle a los eliminados
            limpiar_pantalla()
            alice = -1
            print("------------------------------------------------------OPCIONES-----------------------------------------------------")
            print("")
            print("101- Reglas del juego            102- reglas adicionales activas (despues de que muere un jugador) ")
            print("103- descripcion de reglas adicionales    104- tabla de puntos actual                                    105- terminar el juego")
            print("")
            while alice <0 or alice >100:
                try:
                    alice = int(input(f"{nombres[i]} elige un numero del 0 al 100 "))
                    if alice == 101:
                        tutorial()
                    elif alice == 102:
                        print(reglas_adicionales)
                    elif alice == 103:
                        reglas_adicionales_descripcion()
                    elif alice == 104:
                        print(puntos)
                    elif alice == 105:
                        exit()
                except ValueError:
                    print("selecciona un valor numerico del 0 al 100")
            ronda.append(alice)
        #CAMBIO: mostrar_ganador ahora regresa las listas actualizadas, hay que recibirlas
        nombres, puntos = mostrar_ganador(ronda, nombres, puntos, reglas_adicionales, opciones_de_reglas_adicionales)

    #CUANDO SALE DEL WHILE, YA SOLO QUEDA UN JUGADOR (O NINGUNO)
    limpiar_pantalla()
    if len(nombres) == 1:
        print(f"¡{nombres[0]} gana el juego!")
    else:
        print("Todos fueron eliminados, no hay ganador")
           

def calculo_de_ganador(ronda, media_multiplicada, nombres, usagi):
    #Tengo que sacar dos cosas. el indice del ganador para el numero de jugador y el valor de ese indice en la lista de la ronda
    distancia_menor = 200
    indice_ganador = None
    jugador_ganador = None
    for i in range(len(ronda)):
        if not usagi[i]: #jugadores validos es para la regla de si dos jugadores repiten el mismo numero quedan excluidos del juego
            continue
        distancia = abs(ronda[i] - media_multiplicada)
        if distancia < distancia_menor:
            indice_ganador = i
            distancia_menor = distancia
            jugador_ganador = nombres[i]
    distancia_menor = round(distancia_menor, 2)
    return distancia_menor, jugador_ganador, indice_ganador



def mostrar_ganador(ronda, nombres, puntos, reglas_adicionales, opciones_de_reglas_adicionales):
    limpiar_pantalla() 
    print("Numeros elegidos: ")
    for i, numero in enumerate(ronda):
        print(f"{nombres[i]}: {numero}")
    input()
    #APARTIR DE AQUI VOY A EMPEZAR A HACER LAS REGLAS ADICIONALES (LO HAGO AQUI PORQUE EN ESTA FUNCION TENGO ACCESO A LA LISTA DE NOMBRES ARRIBA LLAMADA)
    #PRIMERO USAGI (SI DOS JUGADORES ELIGEN EL MISMO VALOR QUEDAN DESCALIFICADOS DE LA RONDA)
    usagi = [True] * len(nombres) #CREO UNA LISTA CON LA MISMA CANTIDAD DE TRUES QUE JUGADORES PARA CUANDO LA RECORRA INDICE POR INDICE CHEQUE SI ES POSTIVO/ NEGATIVO
    if "Usagi" in reglas_adicionales:
        for i in range(len(ronda)):
            if ronda.count(ronda[i]) > 1: #esto es para contar cuantas veces se repite el valor que hay en ese indice de la ronda, recuerda que ronda guarda los numeros elegidos, esto comprueba si se repite
                usagi[i] = False #Y pues de si repetirse se vuelve ese indice falso.
        jugadores_repetidos = []
        for i in range(len(nombres)):
            if not usagi[i]:
                jugadores_repetidos.append(nombres[i])
        if len(jugadores_repetidos) > 0:
            nombres_repetidos_texto = ", ".join(jugadores_repetidos)
            print(f"{nombres_repetidos_texto} eligieron el mismo numero y quedan descalificados de ganar esta ronda")
            input()
    
    #chishiya (SI HAY UN 0 y un 100 el 100 va a ganar directamente)
    if "Chishiya" in reglas_adicionales and 0 in ronda and 100 in ronda:
        if ronda.count(100)>1: #la regla esta activa y mas de 1 eligio 100
            print("mas de una persona eligio el 100, asi que no ganaran automaticamente")
            input()
            numeros_validos = []
            for i in range(len(ronda)):
                if usagi[i]:
                    numeros_validos.append(ronda[i])
            media = sum(numeros_validos) / len(numeros_validos)
            media = round(media, 2)
            input()
            print(f"la media de los numeros es {media}")
            input()
            media_multiplicada = round(media * 0.8, 2)
            print(f"{media} multiplicado por 0.8 es... {media_multiplicada}")
            input()
            distancia_menor, jugador_ganador, indice_ganador = calculo_de_ganador(ronda, media_multiplicada, nombres, usagi)
            if jugador_ganador is not None:
                print(f"El jugador mas cercano a '{media_multiplicada}' fue:  {jugador_ganador} con una distancia de {distancia_menor}")
            else:
                print("Todos los jugadores quedaron descalificados esta ronda -- es un empate, nadie pierde puntos")
            input()

        elif ronda.count(100) ==1: #rEGLA ACTIVA Y SOLO UNO ELIGIO 100
            indice_ganador = ronda.index(100) #BUSCO QUIEN ELIGIO EL 100
            jugador_ganador = nombres[indice_ganador]
            distancia_menor = 0
            print(f"Alguien eligio el 0 y alguien eligio el 100 -- ¡{jugador_ganador} gana automaticamente!")
            input()
       
        else:
            numeros_validos = []
            for i in range(len(ronda)):
                if usagi[i]:
                    numeros_validos.append(ronda[i])
            media = round(sum(numeros_validos) / len(numeros_validos), 2)
            print(f"la media de los numeros es {media}")
            input()
            media_multiplicada = round(media * 0.8, 2)
            print(f"{media} multiplicado por 0.8 es... {media_multiplicada}")
            input()
            distancia_menor, jugador_ganador, indice_ganador = calculo_de_ganador(ronda, media_multiplicada, nombres, usagi)
            if jugador_ganador is not None:
                print(f"El jugador mas cercano a '{media_multiplicada}' fue:  {jugador_ganador} con una distancia de {distancia_menor}")
            else:
                print("Todos los jugadores quedaron descalificados esta ronda -- es un empate, nadie pierde puntos")
            input()

    else:
        numeros_validos = []
        for i in range(len(ronda)):
            if usagi[i]:
                numeros_validos.append(ronda[i])
        media = round(sum(numeros_validos) / len(numeros_validos), 2)
        print(f"la media de los numeros es {media}")
        input()
        media_multiplicada = round(media * 0.8, 2)
        print(f"{media} multiplicado por 0.8 es... {media_multiplicada}")
        input()
        distancia_menor, jugador_ganador, indice_ganador = calculo_de_ganador(ronda, media_multiplicada, nombres, usagi)
        if jugador_ganador is not None:
            print(f"El jugador mas cercano a '{media_multiplicada}' fue:  {jugador_ganador} con una distancia de {distancia_menor}")
        else:
            print("Todos los jugadores quedaron descalificados esta ronda -- es un empate, nadie pierde puntos")
        input()

    #RESTA DE LOS PUNTOS APARTIR DE AQUI
    limpiar_pantalla()
    #AQUI VOY A EMPEZAR CON LAS REGLAS DE AGUNI (si un jugadore atina el numero entonces los jugadores pierden 2 puntos en vez de 1)
    if jugador_ganador is None:
        #EMPATE TOTAL -- todos quedaron descalificados, nadie pierde puntos esta ronda
        print("Fue un empate, nadie pierde puntos esta ronda")
    elif "Aguni" in reglas_adicionales and distancia_menor == 0:
        print(f"El jugador {jugador_ganador} adivino el numero exacto")
        print("el resto de los jugadores perderan 2 puntos en vez de 1")
        for i in range(len(nombres)):
            if i != indice_ganador:
                puntos[i] -= 2
    else:
        for i in range(len(nombres)):
            if i != indice_ganador:
                puntos[i] -= 1
    
    print("Puntos actuales")
    #muerte al que alcanze 10 puntos o menos y agregacion de una nueva regla
    nombres_sobrevivientes = []
    puntos_sobrevivientes = []
    for i, nombre in enumerate(nombres):
        print(f"{nombre}: {puntos[i]}")
        if puntos[i] <= -10:
            print("")
            print(f"el jugador {nombre} llego a -10 puntos o menos y ha sido eliminado del juego")
            if len(opciones_de_reglas_adicionales) > 0:
                print("Se ha agregado una nueva regla al juego")
                regla_agregada = random.choice(opciones_de_reglas_adicionales)
                opciones_de_reglas_adicionales.remove(regla_agregada)
                reglas_adicionales.append(regla_agregada)
            else:
                print("Ya no quedan reglas adicionales por agregar")

        else:
            nombres_sobrevivientes.append(nombre)
            puntos_sobrevivientes.append(puntos[i])
    nombres = nombres_sobrevivientes
    puntos = puntos_sobrevivientes
    return nombres, puntos


def main():
    limpiar_pantalla()
    alice=""
    print("Bienvenido a certamen")
    opcion = 0
    while opcion !=1 and opcion != 2:
        try:
            opcion = int(input("1- ya conozco las reglas del juego 2- explicame las reglas:  --> "))
            if opcion !=1 and opcion != 2:
                print("elige una de las opciones mostradas")
        except ValueError:
            print("por favor ingresa un numero valido")
    if opcion == 2:
        tutorial()
        elegir_numeros()
    elif opcion == 1:
        elegir_numeros()
        
main()
