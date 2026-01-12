# ==============================================================================
# Tarea: Tipos de datos e Identificadores
# Descripción: Programa que calcula área y perímetro de un círculo.
#              Usa tipos de datos int, float, str y bool.
# ==============================================================================

import math

def main():
    # --- 1. IDENTIFICADORES Y TIPOS DE DATOS ---
    
    # STRING: Mensaje de bienvenida
    mensaje = "--- Calculadora de Círculo ---" 
    print(mensaje)

    # Solicitamos el radio al usuario
    entrada_usuario = input("Ingresa el radio del círculo (ej: 5.5): ")

    try:
        # FLOAT: Convertimos el texto a número decimal
        radio = float(entrada_usuario)

        # BOOLEAN: Verificamos si el radio es mayor a cero
        es_valido = radio > 0

        if es_valido:
            # Realizamos los cálculos matemáticos
            area = math.pi * (radio ** 2)
            perimetro = 2 * math.pi * radio
            
            # INTEGER: Convertimos a entero solo para mostrar otra variedad de dato
            radio_entero = int(radio)

            # Mostramos resultados 
            print(f"\nResultados para radio: {radio}")
            print(f" -> Área: {area:.2f}")
            print(f" -> Perímetro: {perimetro:.2f}")
            print(f" -> Radio redondeado (Integer): {radio_entero}")
        else:
            print("El radio debe ser un número positivo.")
            
    except ValueError:
        # Esto pasa si escriben letras en vez de números
        # Fíjate que este 'except' está alineado verticalmente con el 'try' de arriba
        print("Error: Debes ingresar un número válido.")

# Ejecutamos la función principal
# Fíjate que esto va pegado a la izquierda (fuera de la función main)
if __name__ == "__main__":
    main()