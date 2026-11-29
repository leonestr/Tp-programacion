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


# ==================================================================
#                   JUEGO 3: SOPA DE LETRAS
# ==================================================================

def crear_matriz(filas:int, columnas:int, valor_inicial:str)->list:
    """
    Crea una matriz con todas las celdas en el mismo valor.

    Argumentos:
        filas (int) = cantidad de filas.
        columnas (int) = cantidad de columnas.
        valor_inicial (s dtr) = valore cada celda.
    Retorna:
        list: la matriz creada.
    """
    matriz = []
    for _ in range(filas):
        fila = []
        for _ in range(columnas):
            fila.append(valor_inicial)
        matriz.append(fila)

    return matriz


def seleccionar_palabras(coleccion:list, cantidad:int)->list:
    """
    Elige palabras al azar de la coleccion, sin repetir.

    Argumentos:
        coleccion (list) = palabras disponibles.
        cantidad (int) = cuantas palabras elegir.
    Retorna:
        list: las palabras elegidas.
    """
    disponibles = coleccion.copy()    # hace una copia superficial
    elegidas = []
    for _ in range(cantidad):
        indice = random.randint(0, len(disponibles) - 1)    # 10 al azar sin repetir.
        elegidas.append(disponibles.pop(indice))

    return elegidas


def puede_ubicarse(matriz:list, palabra:str, fila:int, columna:int, direccion:str)->bool:
    """
    Verifica si la palabra entra en la matriz desde (fila, columna) en esa direccion.
    Cada celda tiene que estar vacia o tener la misma letra (se permite cruzar palabras).

    Argumentos:
        matriz (list) = la matriz de letras.
        palabra (str) = palabra a ubicar.
        fila (int) = fila inicial.
        columna (int) = columna inicial.
        direccion (str) = "H" (horizontal) o "V" (vertical).
    Retorna:
        bool: True si se puede ubicar.
    """
    if direccion == "H" and columna + len(palabra) > len(matriz[0]):
        return False
    if direccion == "V" and fila + len(palabra) > len(matriz):
        return False

    for i in range(len(palabra)):
        if direccion == "H":
            celda = matriz[fila][columna + i]
        else:
            celda = matriz[fila + i][columna]

        if celda != "" and celda != palabra[i]:
            return False

    return True


def ubicar_palabra(matriz:list, palabra:str, fila:int, columna:int, direccion:str)->None:
    """
    Escribe la palabra en la matriz desde (fila, columna) en la direccion indicada.

    Argumentos:
        matriz (list) = la matriz de letras (se modifica).
        palabra (str) = palabra a escribir.
        fila (int) = fila inicial.
        columna (int) = columna inicial.
        direccion (str) = "H" o "V".                                                # Horizontal o Vertical
    Retorna: None
    """
    for i in range(len(palabra)):
        if direccion == "H":
            matriz[fila][columna + i] = palabra[i]
        else:
            matriz[fila + i][columna] = palabra[i]


def colocar_palabras(matriz:list, palabras:list)->dict:
    """
    Ubica cada palabra en una posicion y direccion al azar donde entre.

    Argumentos:
        matriz (list) = matriz vacia (se modifica).
        palabras (list) = palabras a esconder.
    Retorna:
        dict: posiciones de cada palabra -> {palabra: [fila, columna, direccion]}
    """
    posiciones = {}
    direcciones = ["H", "V"]

    for palabra in palabras:
        while True:
            fila = random.randint(0, len(matriz) - 1)
            columna = random.randint(0, len(matriz[0]) - 1)
            direccion = direcciones[random.randint(0, 1)]

            if puede_ubicarse(matriz, palabra, fila, columna, direccion):
                ubicar_palabra(matriz, palabra, fila, columna, direccion)
                posiciones.update({palabra: [fila, columna, direccion]})
                break

    return posiciones


def rellenar_matriz(matriz:list)->None:
    """
    Completa las celdas vacias con letras mayusculas al azar (A-Z).

    Argumentos:
        matriz (list) = la matriz (se modifica).
    Retorna: None
    """
    for i in range(len(matriz)):
        for j in range(len(matriz[i])):
            if matriz[i][j] == "":
                matriz[i][j] = chr(random.randint(ord("A"), ord("Z")))


def mostrar_matriz(matriz:list)->None:
    """
    Muestra la matriz por pantalla con numeros de fila y columna.
    Las palabras ya encontradas se ven en minuscula.

    Argumentos:
        matriz (list) = la matriz de letras.
    Retorna: None
    """
    encabezado = "    "
    for j in range(len(matriz[0])):
        encabezado += f"{j:<3}"
    print(encabezado)

    for i in range(len(matriz)):
        linea = f"{i:<4}"
        for j in range(len(matriz[i])):
            linea += f"{matriz[i][j]:<3}"
        print(linea)


def existe_en_matriz(matriz:list, palabra:str)->bool:
    """
    Busca la palabra en la matriz en sentido horizontal (izq. a der.)
    y vertical (arriba hacia abajo).

    Argumentos:
        matriz (list) = la matriz de letras.
        palabra (str) = palabra a buscar (en mayusculas).
    Retorna:
        bool: True si la palabra aparece en alguna fila o columna.
    """
    # Horizontal: armo cada fila como string y busco la palabra adentro
    for i in range(len(matriz)):
        fila = ""
        for j in range(len(matriz[i])):
            fila += matriz[i][j]
        if palabra in fila.upper():
            return True

    # Vertical: armo cada columna como string
    for j in range(len(matriz[0])):
        columna = ""
        for i in range(len(matriz)):
            columna += matriz[i][j]
        if palabra in columna.upper():
            return True

    return False


def marcar_palabra(matriz:list, palabra:str, posicion:list)->None:
    """
    Pasa a minuscula las letras de una palabra encontrada, para que se vea marcada.

    Argumentos:
        matriz (list) = la matriz de letras (se modifica).
        palabra (str) = palabra encontrada.
        posicion (list) = [fila, columna, direccion] de la palabra.
    Retorna: None
    """
    fila = posicion[0]
    columna = posicion[1]
    direccion = posicion[2]

    for i in range(len(palabra)):
        if direccion == "H":
            matriz[fila][columna + i] = matriz[fila][columna + i].lower()
        else:
            matriz[fila + i][columna] = matriz[fila + i][columna].lower()


def calcular_premio_sopa(encontradas:int, apuesta:int)->int:
    """
    Calcula la ganancia (o perdida) neta segun las palabras encontradas.

    0-1 -> pierde la apuesta | 2-3 -> recupera (0) | 4-5 -> +50%
    6-7 -> +100% | 8-9 -> +150% | 10 -> +200%

    Argumentos:
        encontradas (int) = cantidad de palabras encontradas.
        apuesta (int) = apuesta de la partida.
    Retorna:
        int: puntos a sumar al saldo (negativo si pierde).
    """
    if encontradas <= 1:
        return -apuesta
    elif encontradas <= 3:
        return 0
    elif encontradas <= 5:
        return int(apuesta * 0.5)
    elif encontradas <= 7:
        return apuesta
    elif encontradas <= 9:
        return int(apuesta * 1.5)
    else:
        return apuesta * 2


def jugar_sopa_de_letras(puntaje:int, apuesta:int)->int:
    """
    Juega una partida completa de Sopa de Letras.

    Argumentos:
        puntaje (int) = puntaje actual.
        apuesta (int) = apuesta actual.
    Retorna:
        int: el puntaje despues de la partida.
    """
    coleccion = ["PYTHON", "FUNCION", "MATRIZ", "LISTA", "TUPLA", "ARCHIVO",
                 "BUCLE", "VARIABLE", "CADENA", "ENTERO", "MODULO", "DICCIONARIO",
                 "CONSOLA", "TECLADO", "PANTALLA", "MEMORIA", "INDICE", "RANKING"]            
    cantidad_palabras = 10
    intentos = 12

    matriz = crear_matriz(15, 15, "")
    palabras = seleccionar_palabras(coleccion, cantidad_palabras)
    posiciones = colocar_palabras(matriz, palabras)
    rellenar_matriz(matriz)

    encontradas = []

    print(f"\n===== SOPA DE LETRAS ===== (apuesta: {apuesta})")
    print(f"Hay {cantidad_palabras} palabras escondidas (horizontal o vertical). Tenes {intentos} intentos.")
    print("Escribi SALIR para abandonar la partida.\n")

    while intentos > 0 and len(encontradas) < cantidad_palabras:
        mostrar_matriz(matriz)
        print(f"\nEncontradas: {len(encontradas)}/{cantidad_palabras} | Intentos restantes: {intentos}")
        intento = input("Ingresa una palabra: ").strip().upper()

        if intento == "SALIR":
            print("Abandonaste la partida.")
            break

        intentos -= 1

        if intento in encontradas:
            print("Esa palabra ya la encontraste. Perdiste el intento.")
        elif intento in palabras and existe_en_matriz(matriz, intento):
            encontradas.append(intento)
            marcar_palabra(matriz, intento, posiciones[intento])
            print(f"¡Bien! Encontraste {intento}.")
        else:
            print("Esa palabra no esta en la sopa.")

    print("\nLas palabras escondidas eran:", ", ".join(palabras))

    premio = calcular_premio_sopa(len(encontradas), apuesta)
    puntaje += premio

    if premio < 0:
        print(f"Encontraste {len(encontradas)} palabras. Perdiste {apuesta} puntos. Saldo: {puntaje}")
    elif premio == 0:
        print(f"Encontraste {len(encontradas)} palabras. Recuperas la apuesta. Saldo: {puntaje}")
    else:
        print(f"Encontraste {len(encontradas)} palabras. ¡Ganaste {premio} puntos! Saldo: {puntaje}")

    return puntaje


# ==================================================================
#                      RANKING (ARCHIVO CSV)
# ==================================================================

def pedir_nombre()->str:
    """
    Pide el nombre del jugador. No puede estar vacio ni tener comas
    (la coma es el separador del CSV). Se normaliza con title().

    Argumentos: ninguno.
    Retorna:
        str: el nombre normalizado.
    """
    nombre = input("Ingresa tu nombre: ").strip()

    while nombre == "" or "," in nombre:
        print("El nombre no puede estar vacio ni tener comas.")
        nombre = input("Ingresa tu nombre: ").strip()

    return nombre.title()


def leer_ranking(ruta:str)->dict:
    """
    Lee el archivo de ranking y devuelve un diccionario {nombre: puntaje maximo}.
    Si el archivo no existe, lo crea vacio (abriendolo en modo "a").

    Argumentos:
        ruta (str) = ruta del archivo csv.
    Retorna:
        dict: ranking con un unico puntaje (el mayor) por jugador.
    """
    archivo = open(ruta, "a")   # si no existe lo crea, si existe no lo borra
    archivo.close()

    with open(ruta, "r") as archivo:
        lineas = archivo.readlines()

    ranking = {}
    for linea in lineas:
        linea = linea.strip()
        if linea == "" or linea == "nombre,puntaje":
            continue

        datos = linea.split(",")
        nombre = datos[0]
        puntaje = int(datos[1])

        if nombre not in ranking or puntaje > ranking[nombre]:
            ranking.update({nombre: puntaje})

    return ranking


def guardar_ranking(ruta:str, ranking:dict)->None:
    """
    Guarda el ranking en el archivo csv (una linea por jugador).

    Argumentos:
        ruta (str) = ruta del archivo csv.
        ranking (dict) = {nombre: puntaje maximo}.
    Retorna: None
    """
    with open(ruta, "w") as archivo:
        archivo.write("nombre,puntaje\n")
        for nombre, puntaje in ranking.items():
            archivo.write(f"{nombre},{puntaje}\n")


def actualizar_ranking(ruta:str, nombre:str, puntaje:int)->None:
    """
    Actualiza el ranking al terminar una partida. Conserva todos los registros
    anteriores y el jugador queda una sola vez, con su mayor puntaje.

    Argumentos:
        ruta (str) = ruta del archivo csv.
        nombre (str) = nombre del jugador.
        puntaje (int) = saldo del jugador al terminar la partida.
    Retorna: None
    """
    ranking = leer_ranking(ruta)

    if nombre not in ranking or puntaje > ranking[nombre]:
        ranking.update({nombre: puntaje})
        guardar_ranking(ruta, ranking)


def ordenar_ranking(ranking:dict)->list:
    """
    Pasa el ranking a una lista de [nombre, puntaje] ordenada de mayor a menor
    (ordenamiento burbuja).

    Argumentos:
        ranking (dict) = {nombre: puntaje}.
    Retorna:
        list: lista de [nombre, puntaje] ordenada en forma descendente.
    """
    lista = []
    for nombre, puntaje in ranking.items():
        lista.append([nombre, puntaje])

    for i in range(len(lista) - 1):
        for j in range(len(lista) - 1 - i):
            if lista[j][1] < lista[j + 1][1]:
                auxiliar = lista[j]
                lista[j] = lista[j + 1]
                lista[j + 1] = auxiliar

    return lista


def mostrar_ranking(ruta:str)->None:
    """
    Muestra el top 10 de jugadores ordenado de mayor a menor puntaje.

    Argumentos:
        ruta (str) = ruta del archivo csv.
    Retorna: None
    """
    lista = ordenar_ranking(leer_ranking(ruta))

    print("\n===== RANKING TOP 10 =====")
    if len(lista) == 0:
        print("Todavia no hay partidas registradas.")
        return

    for i in range(len(lista)):
        if i == 10:
            break
        print(f"{i + 1}. {lista[i][0]} - {lista[i][1]} puntos")
