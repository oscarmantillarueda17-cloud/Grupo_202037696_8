# ESCENARIO 2: Copie exactamente este bloque para auditar
# Estudiante: Oscar Augusto Mantilla Rueda

presión = 1.5

for lectura in range(10):

    print("Lectura", lectura + 1, "- Presión:", presión, "Bar")

    if presión >= 6.0:
        print("CRÍTICO: Ruptura inminente. Abortar.")
        break

    if presión < 2.0:
        print("Acción: Inyectando presión a la red")
        presión += 0.5

    elif presión >= 2.0 and presión <= 4.5:
        print("Acción: Flujo nominal estabilizado")
        presión += 0.1

    else:
        print("Acción: Purga de emergencia abierta")
        presión -= 0.8