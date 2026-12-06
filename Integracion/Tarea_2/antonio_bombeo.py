# ESCENARIO 3: Sistema de Bombeo Hidroeléctrico 
# Sensor de nivel ultrasónico Microsonic 
 
def control_bombeo(max_lecturas=20):
    """
    Simula el control de nivel de un sistema de bombeo
    hidroeléctrico mediante un sensor ultrasónico.
    """

    nivel = 10
    monitoreo = True
    lecturas = 0

    print("\n=== SISTEMA DE BOMBEO HIDROELECTRICO ===")
    print("Sensor de nivel ultrasónico Microsonic")

    while monitoreo and lecturas < max_lecturas:

        lecturas += 1

        if nivel == 0 or nivel == 100:
            print("ERROR: Falla de lectura del sensor")
            monitoreo = False

        elif nivel < 15:
            print("Control: Bomba encendida - Nivel bajo")
            nivel += 5

        elif 15 <= nivel <= 85:
            print("Control: Operacion hidraulica normal")
            nivel += 2

        else:
            print("Control: Bomba apagada - Tanque lleno")
            nivel -= 4

        print("Nivel actual:", nivel, "%")

    if lecturas >= max_lecturas and monitoreo:
        print("Fin de simulacion: limite de lecturas alcanzado.")

    print("Total de lecturas:", lecturas)


if __name__ == "__main__":
    control_bombeo()
