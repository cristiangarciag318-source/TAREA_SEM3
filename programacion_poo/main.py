
from mascota import Mascota

def ejecutar_sistema():
    print("=== SISTEMA DE GESTION POO (MODULAR) ===")
    print("Creando e interactuando con los objetos de la clase Mascota...\n")
    mascota_1 = Mascota("Luna", "Gato", 3)
    mascota_2 = Mascota("Max", "Perro", 5)
    mascota_3 = Mascota("Rocco", "Loro", 2) 
    print("--- INFORMACION DE LAS MASCOTAS ---")
    mascota_1.mostrar_informacion()
    mascota_2.mostrar_informacion()
    mascota_3.mostrar_informacion()
    print("-" * 60)
    print("--- ACCIONES (METODOS) ---")
    mascota_1.hacer_sonido()
    mascota_2.hacer_sonido()
    mascota_3.hacer_sonido()
    print("\n¡Proceso de objetos terminado con exito!")
if __name__ == "__main__":
    ejecutar_sistema()