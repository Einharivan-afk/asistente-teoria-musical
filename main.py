# Importamos la librería 'random' que viene incluida en Python.
# Nos servirá para elegir acordes al azar al generar progresiones musicales.
import random

# Lista constante (en mayúsculas por convención) con las 12 notas de la escala cromática
# en notación americana (C=Do, D=Re, E=Mi, F=Fa, G=Sol, A=La, B=Si).
NOTAS = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]


def mostrar_menu():
    """Imprime en pantalla las opciones disponibles para el usuario."""
    print("\n=== ASISTENTE DE TEORÍA MUSICAL ===")
    print("1. Generar escala Mayor")
    print("2. Generar escala Menor natural")
    print("3. Construir acorde básico (Mayor o Menor)")
    print("4. Generar progresión aleatoria (4 acordes)")
    print("5. Ver lista de notas cromáticas")
    print("6. Salir")


def pedir_nota_base():
    """
    Pide una nota al usuario y valida que exista en la lista NOTAS.
    Retorna la posición (índice del 0 al 11) de esa nota en la lista.
    """
    # Ciclo infinito que solo se rompe con 'return' cuando el usuario escribe una nota válida
    while True:
        # .strip() quita espacios extra al inicio/final y .upper() convierte a mayúsculas (ej. 'c#' -> 'C#')
        entrada = input("Ingresa la nota raíz (ej. C, D#, F, A): ").strip().upper()

        # Verificamos si lo que escribió el usuario está dentro de nuestra lista de 12 notas
        if entrada in NOTAS:
            return NOTAS.index(entrada)  # Devuelve la posición numérica (ej. 'C' es 0, 'D' es 2)

        print("Nota no válida. Usa notación americana: C, C#, D, D#, E, F, F#, G, G#, A, A#, B.")


def construir_patron(indice_raiz, intervalos):
    """
    Función reutilizable (motor del programa): recibe el índice de la nota inicial
    y una lista de saltos en semitonos, y devuelve las notas resultantes.
    """
    resultado = []  # Lista vacía donde iremos guardando las notas calculadas

    for salto in intervalos:
        # Sumamos el salto a la posición inicial.
        # El operador módulo (% 12) hace que si pasamos de la posición 11 ('B'),
        # vuelva a empezar desde 0 ('C') de forma circular.
        indice_nota = (indice_raiz + salto) % len(NOTAS)
        resultado.append(NOTAS[indice_nota])

    return resultado


def generar_escala_mayor():
    """Calcula y muestra las 8 notas de una escala mayor."""
    indice_raiz = pedir_nota_base()
    # Distancia en semitonos desde la raíz: Tono(2), Tono(4), Semitono(5), Tono(7), Tono(9), Tono(11), Octava(12)
    intervalos_mayor = [0, 2, 4, 5, 7, 9, 11, 12]
    escala = construir_patron(indice_raiz, intervalos_mayor)

    # ' - '.join(escala) une los elementos de la lista en un solo texto separado por guiones
    print(f"\nEscala Mayor de {NOTAS[indice_raiz]}: {' - '.join(escala)}")


def generar_escala_menor():
    """Calcula y muestra las 8 notas de una escala menor natural."""
    indice_raiz = pedir_nota_base()
    # Distancia en semitonos para la estructura de escala menor natural
    intervalos_menor = [0, 2, 3, 5, 7, 8, 10, 12]
    escala = construir_patron(indice_raiz, intervalos_menor)
    print(f"\nEscala Menor de {NOTAS[indice_raiz]}: {' - '.join(escala)}")


def construir_acorde():
    """Construye una tríada (acorde de 3 notas) Mayor o Menor."""
    indice_raiz = pedir_nota_base()
    tipo = input("Tipo de acorde - escribe 'M' para Mayor o 'm' para Menor: ").strip()

    if tipo == "M":
        # Acorde Mayor: raíz (0), tercera mayor (4 semitonos) y quinta justa (7 semitonos)
        notas_acorde = construir_patron(indice_raiz, [0, 4, 7])
        nombre = f"{NOTAS[indice_raiz]} Mayor"
    elif tipo == "m":
        # Acorde Menor: raíz (0), tercera menor (3 semitonos) y quinta justa (7 semitonos)
        notas_acorde = construir_patron(indice_raiz, [0, 3, 7])
        nombre = f"{NOTAS[indice_raiz]} Menor"
    else:
        print("Tipo no reconocido. Usa 'M' o 'm'.")
        return  # Sale de la función sin hacer nada más si la letra no fue 'M' ni 'm'

    print(f"\nAcorde {nombre}: {' - '.join(notas_acorde)}")


def generar_progresion_aleatoria():
    """Crea una secuencia de 4 acordes armónicamente compatibles con la escala elegida."""
    indice_raiz = pedir_nota_base()
    modo = input("Modo de la escala - escribe 'M' para Mayor o 'm' para Menor: ").strip()

    if modo == "M":
        # Obtenemos las 7 notas base de la escala (sin repetir la octava)
        notas_escala = construir_patron(indice_raiz, [0, 2, 4, 5, 7, 9, 11])
        # Cualidad armónica fija de cada uno de los 7 grados en una escala mayor
        cualidades = ["Mayor", "menor", "menor", "Mayor", "Mayor", "menor", "disminuido"]
        grados_romanos = ["I", "ii", "iii", "IV", "V", "vi", "vii°"]
        nombre_tonalidad = f"{NOTAS[indice_raiz]} Mayor"
    elif modo == "m":
        # Obtenemos las 7 notas base de la escala menor natural
        notas_escala = construir_patron(indice_raiz, [0, 2, 3, 5, 7, 8, 10])
        # Cualidad armónica fija de cada grado en una escala menor natural
        cualidades = ["menor", "disminuido", "Mayor", "menor", "menor", "Mayor", "Mayor"]
        grados_romanos = ["i", "ii°", "III", "iv", "v", "VI", "VII"]
        nombre_tonalidad = f"{NOTAS[indice_raiz]} Menor"
    else:
        print("Modo no reconocido. Usa 'M' o 'm'.")
        return

    # Combinamos las 3 listas paralelas (nota + cualidad + grado romano) en una sola lista de acordes
    acordes_disponibles = []
    for i in range(7):
        acorde_texto = f"{notas_escala[i]} {cualidades[i]} ({grados_romanos[i]})"
        acordes_disponibles.append(acorde_texto)

    # Iniciamos siempre en el primer acorde (tónica, índice 0) para dar estabilidad musical
    progresion = [acordes_disponibles[0]]

    # Agregamos 3 acordes elegidos al azar de los 7 disponibles en esa escala
    for _ in range(3):
        progresion.append(random.choice(acordes_disponibles))

    print(f"\nProgresión sugerida en {nombre_tonalidad}:")
    print("  |  ".join(progresion))


def mostrar_notas():
    """Muestra las 12 notas musicales disponibles en el sistema."""
    print("\nEscala cromática (12 semitonos):")
    print(" | ".join(NOTAS))


def main():
    """Función principal que controla el flujo y el menú del programa."""
    while True:
        mostrar_menu()
        opcion = input("Elige una opción (1-6): ").strip()

        # Estructura condicional que dirige al usuario a la función correspondiente
        if opcion == "1":
            generar_escala_mayor()
        elif opcion == "2":
            generar_escala_menor()
        elif opcion == "3":
            construir_acorde()
        elif opcion == "4":
            generar_progresion_aleatoria()
        elif opcion == "5":
            mostrar_notas()
        elif opcion == "6":
            print("Programa finalizado.")
            break  # Rompe el ciclo 'while True' y termina la ejecución del programa
        else:
            print("Opción inválida. Selecciona un número del 1 al 6.")


# Punto de entrada estándar en Python:
# Garantiza que main() solo se ejecute si corremos este archivo directamente.
if __name__ == "__main__":
    main()
    