
import os
import pickle

# Archivos
ARCHIVO_TXT = "pokedex.txt"
ARCHIVO_BIN = "pokedex.bin"

# ============================
# Funciones para archivo de texto
# ============================

def crear_archivo_texto():
    """Crea el archivo de texto si no existe."""
    if not os.path.exists(ARCHIVO_TXT):
        with open(ARCHIVO_TXT, "w", encoding="utf-8") as f:
            f.write("=== MINI POKEDEX ===\n")
        print("Archivo de texto creado.")

def guardar_elemento_texto(nombre, categoria, año, creador, calificacion):
    """Agrega un nuevo Pokémon al archivo de texto."""
    try:
        if not nombre.strip():
            raise ValueError("El nombre no puede estar vacío.")
        with open(ARCHIVO_TXT, "a", encoding="utf-8") as f:
            f.write(f"{nombre},{categoria},{año},{creador},{calificacion}\n")
        print(f"{nombre} agregado correctamente al archivo de texto.")
    except Exception as e:
        print(f"Error al guardar en archivo de texto: {e}")

def leer_coleccion_texto():
    """Lee y muestra toda la colección desde el archivo de texto."""
    try:
        with open(ARCHIVO_TXT, "r", encoding="utf-8") as f:
            print("\n--- COLECCIÓN COMPLETA ---")
            for linea in f:
                print(linea.strip())
    except FileNotFoundError:
        print("Archivo de texto no encontrado. Crea el archivo primero.")

def buscar_elemento(nombre):
    """Busca un Pokémon por nombre en el archivo de texto."""
    try:
        with open(ARCHIVO_TXT, "r", encoding="utf-8") as f:
            encontrado = False
            for linea in f:
                if nombre.lower() in linea.lower():
                    print("Encontrado:", linea.strip())
                    encontrado = True
            if not encontrado:
                print("No se encontró el elemento.")
    except FileNotFoundError:
        print("Archivo de texto no encontrado.")


# ============================
# Funciones para archivo binario
# ============================

def guardar_datos_binarios(nombre, nivel_poder, popularidad, rareza):
    """Guarda datos binarios asociados a un Pokémon."""
    try:
        datos = {nombre: {"nivel_poder": nivel_poder,
                          "popularidad": popularidad,
                          "rareza": rareza}}
        with open(ARCHIVO_BIN, "ab") as f:
            pickle.dump(datos, f)
        print(f"Datos binarios de {nombre} guardados correctamente.")
    except Exception as e:
        print(f"Error al guardar en binario: {e}")

def leer_datos_binarios():
    """Lee y muestra todos los datos binarios."""
    try:
        with open(ARCHIVO_BIN, "rb") as f:
            print("\n--- DATOS BINARIOS ---")
            while True:
                try:
                    datos = pickle.load(f)
                    print(datos)
                except EOFError:
                    break
    except FileNotFoundError:
        print("Archivo binario no encontrado.")
    except Exception as e:
        print(f"Error al leer archivo binario: {e}")


# ============================
# Menú interactivo
# ============================

def menu():
    crear_archivo_texto()
    while True:
        print("\n===== MI COLECCIÓN DIGITAL =====")
        print("1. Agregar elemento")
        print("2. Mostrar colección completa")
        print("3. Buscar elemento por nombre")
        print("4. Mostrar datos binarios")
        print("5. Salir")

        try:
            opcion = int(input("Selecciona una opción: "))
            if opcion == 1:
                nombre = input("Nombre del Pokémon: ")
                categoria = input("Categoría (tipo): ")
                año = input("Año de aparición: ")
                creador = input("Creador: ")
                calificacion = input("Calificación (1-10): ")

                guardar_elemento_texto(nombre, categoria, año, creador, calificacion)

                try:
                    nivel_poder = int(input("Nivel de poder (1-100): "))
                    popularidad = int(input("Popularidad (1-100): "))
                    rareza = int(input("Rareza (1-100): "))
                    guardar_datos_binarios(nombre, nivel_poder, popularidad, rareza)
                except ValueError:
                    print("Error: Debes ingresar números enteros para los datos binarios.")

            elif opcion == 2:
                leer_coleccion_texto()

            elif opcion == 3:
                nombre = input("Nombre a buscar: ")
                buscar_elemento(nombre)

            elif opcion == 4:
                leer_datos_binarios()

            elif opcion == 5:
                print("Saliendo del sistema...")
                break
            else:
                print("Opción inválida. Intenta de nuevo.")

        except ValueError:
            print("Error: Debes ingresar un número válido.")
        finally:
            print("Operación finalizada.\n")


# ============================
# Programa principal
# ============================

if __name__ == "__main__":
    menu()


