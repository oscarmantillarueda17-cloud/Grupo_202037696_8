# ESCENARIO 1: Sensor BME680
# Script de consulta segura usando .get()

mapa_bme680 = {
    "0x60": {
        "status": True,
        "calib_val": 12,
        "limit": 100
    },
    "0x61": {
        "status": True,
        "calib_val": 55,
        "limit": 200
    },
    "0x62": {
        "status": False,
        "calib_val": 88,
        "limit": 90
    }
}

# Control numerico para limitar las consultas
MAX_CONSULTAS = 5
consultas = 0

print("=== CONSULTA SEGURA DEL SENSOR BME680 ===")
print("Puede consultar una direccion o un campo.")
print("Ejemplos: 0x60, status, calib_val, limit")

while consultas < MAX_CONSULTAS:
    busqueda = input(
        "\nIngrese una direccion o campo (o 'salir'): "
    ).strip()

    if busqueda.lower() == "salir":
        print("Consulta finalizada por el usuario.")
        break

    consultas += 1
    clave = busqueda.lower()

    # Buscar por direccion hexadecimal
    registro = mapa_bme680.get(clave)

    if registro is not None:
        print(f"\nRegistro encontrado: {clave}")
        print(f"Estado: {registro.get('status', 'No disponible')}")
        print(f"Calibracion: {registro.get('calib_val', 'No disponible')}")
        print(f"Limite: {registro.get('limit', 'No disponible')}")

    else:
        # Buscar por nombre de campo en todos los registros
        encontrado = False

        for direccion, datos in mapa_bme680.items():
            if clave in datos:
                print(
                    f"{direccion} -> {clave}: "
                    f"{datos.get(clave, 'No disponible')}"
                )
                encontrado = True

        if not encontrado:
            print("No se encontro la direccion o el campo solicitado.")

print("\nTotal de consultas realizadas:", consultas)
print("Programa terminado.")
