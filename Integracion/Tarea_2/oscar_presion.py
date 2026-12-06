
# ESCENARIO 2: Sistema de control de presion
# Estudiante: Oscar Augusto Mantilla Rueda

def control_presion(presion_inicial=1.5, max_lecturas=10):

    presion = presion_inicial

    print("\n=== SISTEMA DE CONTROL DE PRESION ===")

    for lectura in range(max_lecturas):

        print(
            "Lectura", lectura + 1,
            "- Presion:", round(presion, 2), "Bar"
        )

        if presion >= 6.0:
            print("CRITICO: Ruptura inminente. Abortar.")
            break

        if presion < 2.0:
            print("Accion: Inyectando presion a la red")
            presion += 0.5

        elif 2.0 <= presion <= 4.5:
            print("Accion: Flujo nominal estabilizado")
            presion += 0.1

        else:
            print("Accion: Purga de emergencia abierta")
            presion -= 0.8

    print("Presion final:", round(presion, 2), "Bar")
    print("Simulacion finalizada.")


if __name__ == "__main__":
    control_presion()
