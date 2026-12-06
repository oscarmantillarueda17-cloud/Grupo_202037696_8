
# ==========================================================
# PROYECTO COLABORATIVO - FASE 5
# INTEGRACION DE MODULOS
# Lenguajes Interpretados
#
# Integrantes:
# Antonio - Cielo - Oscar
# ==========================================================

# IMPORTACION DE LOS MODULOS DE LA TAREA 2

from Tarea_2.antonio_bombeo import control_bombeo
from Tarea_2.cielo_baterias import control_baterias
from Tarea_2.oscar_presion import control_presion

# IMPORTACION DE LOS MODULOS DE LA TAREA 3

from Tarea_3.antonio_modbus import mostrar_configuracion_modbus
from Tarea_3.cielo_mpu6050 import mostrar_registros_mpu
from Tarea_3.oscar_bme680 import ejecutar_consultas_bme680


# ==========================================================
# FUNCION DEL MENU PRINCIPAL
# ==========================================================

def menu_principal():

    while True:

        print("\n")
        print("=" * 55)
        print("       SISTEMA INTEGRADO DE SENSORES Y CONTROL")
        print("              PROYECTO COLABORATIVO")
        print("=" * 55)

        print("\n--- TAREA 2: SISTEMAS DE CONTROL ---")
        print("1. Sistema de bombeo hidroelectrico - Antonio")
        print("2. Sistema de control de baterias - Cielo")
        print("3. Sistema de control de presion - Oscar")

        print("\n--- TAREA 3: SENSORES Y COMUNICACION ---")
        print("4. Configuracion Modbus - Antonio")
        print("5. Configuracion sensor MPU6050 - Cielo")
        print("6. Consulta segura sensor BME680 - Oscar")

        print("\n0. Salir del programa")

        print("=" * 55)

        opcion = input("\nSeleccione una opcion: ").strip()

        if opcion == "1":

            print("\nEjecutando sistema de bombeo...")
            control_bombeo()

        elif opcion == "2":

            print("\nEjecutando control de baterias...")
            control_baterias()

        elif opcion == "3":

            print("\nEjecutando control de presion...")
            control_presion()

        elif opcion == "4":

            print("\nConsultando configuracion Modbus...")
            mostrar_configuracion_modbus()

        elif opcion == "5":

            print("\nConsultando registros MPU6050...")
            mostrar_registros_mpu()

        elif opcion == "6":

            print("\nEjecutando consulta segura BME680...")
            ejecutar_consultas_bme680()

        elif opcion == "0":

            print("\nFinalizando sistema integrado...")
            print("Gracias por utilizar el programa.")
            break

        else:

            print("\nOpcion no valida. Intente nuevamente.")


# ==========================================================
# EJECUCION DEL PROGRAMA PRINCIPAL
# ==========================================================

if __name__ == "__main__":
    menu_principal()
