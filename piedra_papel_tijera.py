"""
Piedra, papel o tijera
Actividad: A. Autónomo 2 - Lógica de Programación (Paso 2)

Funcionalidades:
- Jugador contra computadora
- Validación de entradas incorrectas
- Marcador de victorias, derrotas y empates
- Modo "mejor de 3" o partida libre
"""

import random

# Opciones válidas del juego
OPCIONES = ["piedra", "papel", "tijera"]

# Reglas: cada opción vence a otra
# (se usa un diccionario para no repetir muchos if/elif)
VENCE_A = {
    "piedra": "tijera",
    "papel": "piedra",
    "tijera": "papel",
}


def pedir_jugada():
    """Pide la jugada al usuario hasta que escriba una opción válida."""
    while True:  # Bucle: se repite hasta recibir una entrada correcta
        jugada = input("Elige piedra, papel o tijera: ").strip().lower()
        if jugada in OPCIONES:
            return jugada
        print("Opción no válida. Intenta de nuevo.")


def jugada_computadora():
    """La computadora elige una opción al azar."""
    return random.choice(OPCIONES)


def decidir_ganador(jugador, computadora):
    """
    Compara las jugadas y devuelve:
    'jugador', 'computadora' o 'empate'
    """
    if jugador == computadora:
        return "empate"
    elif VENCE_A[jugador] == computadora:
        return "jugador"
    else:
        return "computadora"


def jugar_ronda(marcador):
    """Juega una ronda, muestra el resultado y actualiza el marcador."""
    jugador = pedir_jugada()
    computadora = jugada_computadora()
    print(f"Tú elegiste: {jugador} | La computadora eligió: {computadora}")

    resultado = decidir_ganador(jugador, computadora)

    # Condicionales: se actualiza el marcador según el resultado
    if resultado == "jugador":
        print("¡Ganaste esta ronda!")
        marcador["victorias"] += 1
    elif resultado == "computadora":
        print("Perdiste esta ronda.")
        marcador["derrotas"] += 1
    else:
        print("Empate.")
        marcador["empates"] += 1


def mostrar_marcador(marcador):
    """Imprime el marcador actual."""
    print(
        f"Marcador -> Victorias: {marcador['victorias']} | "
        f"Derrotas: {marcador['derrotas']} | "
        f"Empates: {marcador['empates']}"
    )


def mejor_de_tres(marcador):
    """Juega hasta que alguien llegue a 2 victorias."""
    victorias_jugador = 0
    victorias_pc = 0

    while victorias_jugador < 2 and victorias_pc < 2:
        antes_j = marcador["victorias"]
        antes_pc = marcador["derrotas"]

        jugar_ronda(marcador)

        # Se cuentan solo las rondas que tuvieron ganador
        if marcador["victorias"] > antes_j:
            victorias_jugador += 1
        elif marcador["derrotas"] > antes_pc:
            victorias_pc += 1

        mostrar_marcador(marcador)

    if victorias_jugador == 2:
        print("¡Ganaste la serie!")
    else:
        print("La computadora ganó la serie.")


def partida_libre(marcador):
    """Juega rondas hasta que el usuario decida parar."""
    seguir = "s"
    while seguir == "s":
        jugar_ronda(marcador)
        mostrar_marcador(marcador)
        seguir = input("¿Jugar otra ronda? (s/n): ").strip().lower()


def menu():
    """Menú principal del programa."""
    marcador = {"victorias": 0, "derrotas": 0, "empates": 0}

    print("=== PIEDRA, PAPEL O TIJERA ===")
    while True:
        print("\n1. Mejor de 3")
        print("2. Partida libre")
        print("3. Salir")
        opcion = input("Elige una opción: ").strip()

        if opcion == "1":
            mejor_de_tres(marcador)
        elif opcion == "2":
            partida_libre(marcador)
        elif opcion == "3":
            print("Marcador final:")
            mostrar_marcador(marcador)
            print("¡Gracias por jugar!")
            break
        else:
            print("Opción no válida.")


# Punto de entrada del programa
if __name__ == "__main__":
    menu()
