"""
Módulo: calculadora.py
Descripción: Programa básico que permite al usuario ingresar números
y realizar una suma con validación de datos.


Autor: juanito que araña
"""

class CalculadoraBasica:
    """Clase que contiene operaciones básicas"""

    def sumar_numeros(self, numero_uno, numero_dos):
        """Retorna la suma de dos números"""
        return numero_uno + numero_dos


def solicitar_numero(mensaje):
    """
    Solicita un número al usuario con validación.
    Evita que el programa falle si se ingresan letras.
    """
    while True:
        try:
            return float(input(mensaje))
        except ValueError:
            print("Error: ingrese un número válido.")


def mostrar_menu():
    """Muestra el menú principal"""
    print("\n=== CALCULADORA BÁSICA ===")
    print("1. Sumar")
    print("2. Salir")


def main():
    """Función principal del programa"""
    calculadora = CalculadoraBasica()

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            numero_uno = solicitar_numero("Ingrese el primer número: ")
            numero_dos = solicitar_numero("Ingrese el segundo número: ")

            resultado = calculadora.sumar_numeros(numero_uno, numero_dos)
            print(f"Resultado: {resultado}")

        elif opcion == "2":
            print("Saliendo del programa...")
            break

        else:
            print("Opción no válida, intente nuevamente.")


if __name__ == "__main__":
    main()