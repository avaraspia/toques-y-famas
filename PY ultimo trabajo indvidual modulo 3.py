import matplotlib.pyplot as plt
import random

# lista global para guardar los intentos 
ranking_juegos = []

def generar_numero():
    return "".join(map(str, random.sample(range(10), 4)))

def calcular_toques_famas(secreto, intento):
    famas = sum(s == i for s, i in zip(secreto, intento))
    toques = sum(i in secreto for i in intento) - famas
    return toques, famas

def mostrar_ranking():
    if not ranking_juegos:
        print("Aún no hay juegos registrados para el ranking.")
        return
    
    # tomar los últimos 10 juegos
    ultimos = ranking_juegos[-10:]
    # ordenarlos de mayor a menor
    ultimos_ordenados = sorted(ultimos, reverse=True)

    plt.bar(range(1, len(ultimos_ordenados)+1), ultimos_ordenados, color="blue")
    plt.xlabel("Juegos (últimos 10)")
    plt.ylabel("Cantidad de intentos")
    plt.title("Ranking de los últimos 10 juegos (mayor a menor)")
    plt.show()

def jugar():
    secreto = generar_numero()
    intentos = 0

    print("Bienvenido al juego Toques y Famas")

    while True:
        intento = input("Ingresa un número de 4 cifras: ")
        if len(intento) != 4 or not intento.isdigit():
            print("entrada invalida. Intenta nuevamente.")
            continue

        intentos += 1

        toques, famas = calcular_toques_famas(secreto, intento)
        print(f"{toques} Toques - {famas} Famas")

        if famas == 4:
            print(f"¡felicidades! Adivinaste el número en {intentos} intentos")
            break

    # guardar los intentos de este juego en el ranking global
    ranking_juegos.append(intentos)
    # mostrar grafico 
    mostrar_ranking()

# Ejemplo de ejecución
if __name__ == "__main__":
    while True:
        jugar()
        otra = input("¿Quieres jugar otra partida?: presiona s").lower()
        if otra != "s":
            break
