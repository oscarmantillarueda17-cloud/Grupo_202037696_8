
# ESCENARIO 5: Sistema de proteccion de baterias

def control_baterias(voltios_inicial=24.0, max_lecturas=10):

    voltios = voltios_inicial
    chequeo_baterias = True
    lecturas = 0

    print("\n=== SISTEMA DE CONTROL DE BATERIAS ===")

    while chequeo_baterias and lecturas < max_lecturas:

        if voltios > 30:
            print("PELIGRO: Sobretension extrema. Fusible abierto.")
            chequeo_baterias = False

        elif voltios < 21:
            print("Proteccion: Desconexion de carga por descarga")
            voltios += 1.0

        elif voltios >= 21 and voltios <= 27.5:
            print("Proteccion: Sistema operativo en flotacion")
            voltios += 0.2

        else:
            print("Proteccion: Disipador termico activado")
            voltios -= 1.5

        lecturas += 1
        print("Voltaje actual:", round(voltios, 2), "V")

    print("Total de lecturas:", lecturas)
    print("Simulacion finalizada.")


if __name__ == "__main__":
    control_baterias()
