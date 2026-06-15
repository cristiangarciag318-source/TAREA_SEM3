
nombres_mascotas = []
especies_mascotas = []
edades_mascotas = []
def registrar_mascota():
    print("\n--- REGISTRAR NUEVA MASCOTA ---")
    nombre = input("Ingrese el nombre de la mascota: ").strip()
    especie = input("Ingrese la especie (ej. Perro, Gato, Ave): ").strip()
    while True:
        try:
            edad = int(input("Ingrese la edad de la mascota (en anios): "))
            if edad >= 0:
                break
            else:
                print("La edad no puede ser un numero negativo.")
        except ValueError:
            print("Entrada invalida. Por favor, ingrese un numero entero.")
    nombres_mascotas.append(nombre)
    especies_mascotas.append(especie)
    edades_mascotas.append(edad)
    print(f"¡{nombre} ha sido registrado(a) con exito")
def mostrar_mascotas():
    print("\n--- REPORTE DE MASCOTAS REGISTRADAS ---")
    total_mascotas = len(nombres_mascotas)
    if total_mascotas == 0:
        print("No se han encontrado mascotas registradas en el sistema.")
        return
    print(f"{'ID':<5} | {'Nombre':<15} | {'Especie':<15} | {'Edad':<5}")
    print("-" * 50)
    for i in range(total_mascotas):
        print(f"{i + 1:<5} | {nombres_mascotas[i]:<15} | {especies_mascotas[i]:<15} | {edades_mascotas[i]:<5} anios")
def ejecutar_menu():
    while True:
        print("    SISTEMA DE GESTION TRADICIONAL   <")
        print("1. Registrar Mascota")
        print("2. Mostrar Mascotas")
        print("3. Salir")
        opcion = input("Seleccione una opcion (1-3): ").strip()
        if opcion == "1":
            registrar_mascota()
        elif opcion == "2":
            mostrar_mascotas()
        elif opcion == "3":
            print("\nFinalizando el sistema tradicional. ¡Hasta luego!")
            break
        else:
            print("Opcion no valida. Por favor, elija 1, 2 o 3.")
if __name__ == "__main__":
    ejecutar_menu()