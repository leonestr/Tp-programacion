import random


# ==================================================================
#                       FUNCIONES GENERALES
# ==================================================================

def es_numero(texto:str)->bool:
    """
    Verifica que un texto no este vacio y tenga solo digitos.

    Argumentos:
        texto (str) = texto a verificar.
    Retorna:
        bool: True si es un numero entero positivo valido.
    """
    if len(texto) == 0:
        return False

    for i in range(len(texto)):
        if texto[i] < "0" or texto[i] > "9":
            return False

    return True


def pedir_apuesta(puntaje:int)->int:
    """
    Pide una apuesta nueva hasta que sea un entero entre 1 y el puntaje.

    Argumentos:
        puntaje (int) = puntaje disponible del jugador.
    Retorna:
        int: la apuesta valida.
    """
    print(f"Su saldo es de: {puntaje}")
    texto = input("¿Cuantos puntos desea apostar?: ")

    while es_numero(texto) == False or int(texto) < 1 or int(texto) > puntaje:
        print("La apuesta debe ser un numero entero entre 1 y su saldo.")
        texto = input("¿Cuantos puntos desea apostar?: ")

    return int(texto)


def ajustar_apuesta(apuesta:int, puntaje:int)->int:
    """
    Si despues de jugar el puntaje no alcanza para la apuesta actual,
    la vuelve a la apuesta minima (1 punto).

    Argumentos:
        apuesta (int) = apuesta actual.
        puntaje (int) = puntaje actual.
    Retorna:
        int: la apuesta ajustada.
    """
    if apuesta > puntaje and puntaje > 0:
        apuesta = 1
        print(f"Su saldo no alcanza para la apuesta anterior. Apuesta ajustada a: {apuesta}")

    return apuesta


# ==================================================================
#                   JUEGO 1: TRAGAMONEDAS
# ==================================================================

def generar_tirada()->list:
    """
    Genera una fila de 3 caracteres al azar.

    Argumentos: ninguno.
    Retorna:
        list: los 3 caracteres sorteados.
    """
    caracteres = ["A", "B", "C", "D", "E", "0", "7"]
    tirada = []

    for _ in range(3):
        indice_random = random.randint(0, len(caracteres) - 1)
        tirada.append(caracteres[indice_random])

    return tirada


def calcular_resultado_tragamonedas(tirada:list, apuesta:int, puntaje:int)->int:
    """
    Evalua la tirada y devuelve el puntaje actualizado.

    Tres "7" -> gana 10 veces la apuesta.
    Tres "0" -> pierde todos los puntos.
    Tres iguales -> gana 5 veces la apuesta.
    Dos iguales -> gana 2 veces la apuesta.
    Todos distintos -> pierde la apuesta.

    Argumentos:
        tirada (list) = los 3 caracteres.
        apuesta (int) = apuesta actual.
        puntaje (int) = puntaje antes de jugar.
    Retorna:
        int: el puntaje despues de jugar.
    """
    if tirada[0] == "7" and tirada[1] == "7" and tirada[2] == "7":
        puntaje += apuesta * 10
        print(f"¡JACKPOT! Usted gano {apuesta * 10} puntos, tiene {puntaje}")

    elif tirada[0] == "0" and tirada[1] == "0" and tirada[2] == "0":
        puntaje -= puntaje
        print("USTED PERDIO. Su puntaje es 0. Hasta la proxima.")

    elif tirada[0] == tirada[1] and tirada[1] == tirada[2]:
        puntaje += apuesta * 5
        print(f"Usted gano {apuesta * 5} puntos, tiene {puntaje}")

    elif tirada[0] == tirada[1] or tirada[0] == tirada[2] or tirada[1] == tirada[2]:
        puntaje += apuesta * 2
        print(f"Usted gano {apuesta * 2} puntos, tiene {puntaje}")

    else:
        puntaje -= apuesta
        print(f"PERDIO. -{apuesta} puntos, ahora tiene {puntaje} puntos")

    return puntaje


def jugar_tragamonedas(puntaje:int, apuesta:int)->int:
    """
    Juega una tirada del tragamonedas.

    Argumentos:
        puntaje (int) = puntaje actual.
        apuesta (int) = apuesta actual.
    Retorna:
        int: el puntaje actualizado.
    """
    tirada = generar_tirada()
    print(f"\n| {tirada[0]} | {tirada[1]} | {tirada[2]} |\n")

    return calcular_resultado_tragamonedas(tirada, apuesta, puntaje)


# ==================================================================
#                     JUEGO 2: BLACKJACK
# ==================================================================
# Cada carta es un numero del 1 al 13:
# 1 = As, 2 a 10 = su numero, 11 = J, 12 = Q, 13 = K.

def sacar_carta()->int:
    """
    Saca una carta al azar.

    Argumentos: ninguno.
    Retorna:
        int: numero de carta entre 1 y 13.
    """
    return random.randint(1, 13)


def nombre_carta(carta:int)->str:
    """
    Devuelve como se muestra la carta en pantalla.

    Argumentos:
        carta (int) = numero de carta (1 a 13).
    Retorna:
        str: "A", "J", "Q", "K" o el numero como texto.
    """
    if carta == 1:
        return "A"
    elif carta == 11:
        return "J"
    elif carta == 12:
        return "Q"
    elif carta == 13:
        return "K"
    else:
        return str(carta)


def valor_carta(carta:int)->int:
    """
    Devuelve cuanto vale la carta. El As vale 11 (si hace falta se baja a 1 despues).

    Argumentos:
        carta (int) = numero de carta (1 a 13).
    Retorna:
        int: valor de la carta.
    """
    if carta == 1:
        return 11
    elif carta > 10:
        return 10
    else:
        return carta


def calcular_puntaje_mano(mano:list)->int:
    """
    Calcula el puntaje de una mano. Cada As cuenta 11, pero si la mano
    se pasa de 21 los Ases se van pasando a 1 (resta 10) hasta no pasarse.

    Argumentos:
        mano (list) = cartas de la mano (numeros del 1 al 13).
    Retorna:
        int: puntaje final de la mano.
    """
    suma = 0
    cantidad_ases = 0

    for i in range(len(mano)):
        suma += valor_carta(mano[i])
        if mano[i] == 1:
            cantidad_ases += 1

    while suma > 21 and cantidad_ases > 0:
        suma -= 10
        cantidad_ases -= 1

    return suma


def mostrar_mano(nombre:str, mano:list)->None:
    """
    Muestra las cartas de una mano y su puntaje.

    Argumentos:
        nombre (str) = de quien es la mano ("Jugador" o "Banca").
        mano (list) = cartas de la mano.
    Retorna: None
    """
    print(f"{nombre}: ", end="")
    for i in range(len(mano)):
        print(f"[{nombre_carta(mano[i])}]", end=" ")
    print(f"-> {calcular_puntaje_mano(mano)} puntos")


def turno_jugador(mano:list)->int:
    """
    Turno del jugador: pide cartas hasta plantarse o llegar/pasarse de 21.
    Las cartas nuevas se agregan a la lista mano.

    Argumentos:
        mano (list) = cartas del jugador.
    Retorna:
        int: puntaje final del jugador.
    """
    while calcular_puntaje_mano(mano) < 21:
        opcion = input("1) Pedir carta  2) Plantarse: ")

        match opcion:
            case "1":
                mano.append(sacar_carta())
                mostrar_mano("Jugador", mano)
            case "2":
                break
            case _:
                print("Opcion invalida.")

    return calcular_puntaje_mano(mano)


def turno_banca(mano:list)->int:
    """
    Turno de la banca: muestra la carta oculta y pide cartas
    mientras tenga menos de 17.

    Argumentos:
        mano (list) = cartas de la banca.
    Retorna:
        int: puntaje final de la banca.
    """
    print("\nLa banca revela su carta oculta:")
    mostrar_mano("Banca", mano)

    while calcular_puntaje_mano(mano) < 17:
        mano.append(sacar_carta())
        print("La banca pide carta...")
        mostrar_mano("Banca", mano)

    return calcular_puntaje_mano(mano)


def calcular_resultado_blackjack(puntos_jugador:int, puntos_banca:int, apuesta:int, puntaje:int)->int:
    """
    Define el resultado de la ronda y devuelve el puntaje actualizado.

    Jugador se pasa de 21 -> pierde la apuesta.
    Banca se pasa de 21 -> el jugador recibe el doble de lo apostado.
    Si nadie se pasa gana el mayor. Empate = push (se devuelve la apuesta).

    Argumentos:
        puntos_jugador (int) = puntos finales del jugador.
        puntos_banca (int) = puntos finales de la banca.
        apuesta (int) = apuesta de la ronda.
        puntaje (int) = puntaje antes de la ronda.
    Retorna:
        int: el puntaje despues de la ronda.
    """
    if puntos_jugador > 21:
        puntaje -= apuesta
        print(f"Te pasaste de 21. Perdiste {apuesta} puntos. Saldo: {puntaje}")
    elif puntos_banca > 21:
        puntaje += apuesta
        print(f"La banca se paso de 21. ¡Ganaste {apuesta} puntos! Saldo: {puntaje}")
    elif puntos_jugador > puntos_banca:
        puntaje += apuesta
        print(f"¡Ganaste {apuesta} puntos! Saldo: {puntaje}")
    elif puntos_jugador < puntos_banca:
        puntaje -= apuesta
        print(f"Gana la banca. Perdiste {apuesta} puntos. Saldo: {puntaje}")
    else:
        print(f"Empate (push). Se devuelve la apuesta. Saldo: {puntaje}")

    return puntaje


def jugar_blackjack(puntaje:int, apuesta:int)->int:
    """
    Juega una ronda completa de BlackJack simplificado.

    Argumentos:
        puntaje (int) = puntaje actual.
        apuesta (int) = apuesta actual.
    Retorna:
        int: el puntaje despues de la ronda.
    """
    print(f"\n========== BLACKJACK ========== (apuesta: {apuesta})")

    mano_jugador = []
    mano_banca = []

    # Reparto inicial: 2 cartas a cada uno
    for _ in range(2):
        mano_jugador.append(sacar_carta())
        mano_banca.append(sacar_carta())

    # La segunda carta de la banca queda oculta
    print(f"Banca: [{nombre_carta(mano_banca[0])}] [?]")
    mostrar_mano("Jugador", mano_jugador)

    puntos_jugador = turno_jugador(mano_jugador)

    if puntos_jugador > 21:
        puntos_banca = calcular_puntaje_mano(mano_banca)
    else:
        puntos_banca = turno_banca(mano_banca)

    return calcular_resultado_blackjack(puntos_jugador, puntos_banca, apuesta, puntaje)