import funciones


puntaje = 100
apuesta = 10

mensaje_principal = '''
1) Jugar Tragamonedas.
2) Jugar BlackJack.
3) Cambiar Apuesta.
4) Salir.

Elegí una opción: '''

mensaje_esperar = "Ingresá enter para continuar..."

while True:
    if puntaje <= 0:
        print("Te quedaste sin puntos.")
        break

    print(f"\nSaldo: {puntaje} | Apuesta actual: {apuesta}")
    opcion = input(mensaje_principal)

    match opcion:
        case "1":
            puntaje = funciones.jugar_tragamonedas(puntaje, apuesta)
            apuesta = funciones.ajustar_apuesta(apuesta, puntaje)
        case "2":
            puntaje = funciones.jugar_blackjack(puntaje, apuesta)
            apuesta = funciones.ajustar_apuesta(apuesta, puntaje)
        case "3":
            apuesta = funciones.pedir_apuesta(puntaje)
            print(f"APUESTA CAMBIADA A: {apuesta}")
        case "4":
            break
        case _:
            print("Opción inválida.")

    input(mensaje_esperar)

print("SALIÓ DEL JUEGO")
print(f"SALDO FINAL: {puntaje}")
print("Programa finalizado.")
