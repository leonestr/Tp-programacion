import funciones


RUTA_RANKING = "ranking.csv"

puntaje = 100
apuesta = 10

mensaje_principal = '''
1) Jugar Tragamonedas.
2) Jugar BlackJack.
3) Jugar Sopa de Letras.
4) Cambiar Apuesta.
5) Mostrar Ranking.
6) Salir.

Elegi una opcion: '''

mensaje_esperar = "Ingresa enter para continuar..."

nombre = funciones.pedir_nombre()
print(f"¡Bienvenido/a, {nombre}!")

while True:
    if puntaje <= 0:
        print("Te quedaste sin puntos.")
        break

    print(f"\nJugador: {nombre} | Saldo: {puntaje} | Apuesta actual: {apuesta}")
    opcion = input(mensaje_principal)

    match opcion:
        case "1":
            puntaje = funciones.jugar_tragamonedas(puntaje, apuesta)
            funciones.actualizar_ranking(RUTA_RANKING, nombre, puntaje)
            apuesta = funciones.ajustar_apuesta(apuesta, puntaje)
        case "2":
            puntaje = funciones.jugar_blackjack(puntaje, apuesta)
            funciones.actualizar_ranking(RUTA_RANKING, nombre, puntaje)
            apuesta = funciones.ajustar_apuesta(apuesta, puntaje)
        case "3":
            puntaje = funciones.jugar_sopa_de_letras(puntaje, apuesta)
            funciones.actualizar_ranking(RUTA_RANKING, nombre, puntaje)
            apuesta = funciones.ajustar_apuesta(apuesta, puntaje)
        case "4":
            apuesta = funciones.pedir_apuesta(puntaje)
            print(f"APUESTA CAMBIADA A: {apuesta}")
        case "5":
            funciones.mostrar_ranking(RUTA_RANKING)
        case "6":
            break
        case _:
            print("Opcion invalida.")

    input(mensaje_esperar)

print(f"SALIO DEL JUEGO, {nombre}")
print(f"SALDO FINAL: {puntaje}")
print("Programa finalizado.")
