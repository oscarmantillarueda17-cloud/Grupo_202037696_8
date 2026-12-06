
# ==================================================
# TAREA 3 - ESCENARIO 1
# Sensor BME680
# Estudiante: Oscar Augusto Mantilla Rueda
# Consulta segura usando .get()
# ==================================================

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

MAX_CONSULTAS = 5


# Funcion para consultar direcciones o campos
def consultar_bme680(busqueda):

    clave = busqueda.strip().lower()

    registro = mapa_bme680.get(clave)

    if registro is not None:

        print("\nRegistro encontrado:", clave)
        print("Estado:", registro.get("status", "No disponible"))
        print("Calibracion:", registro.get("calib_val", "No disponible"))
        print("Limite:", registro.get("limit", "No disponible"))

    else:

        encontrado = False

        for direccion, datos in mapa_bme680.items():

            if clave in datos:

                print(
                    direccion, "->", clave, ":",
                    datos.get(clave, "No disponible")
                )

                encontrado = True

        if not encontrado:
            print("No se encontro la direccion o el campo solicitado.")


# Funcion para ejecutar consultas desde el programa independiente
def ejecutar_consultas_bme680():

    consultas = 0

    print("\n=== CONSULTA SEGURA DEL SENSOR BME680 ===")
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

        consultar_bme680(busqueda)

    print("\nTotal de consultas realizadas:", consultas)
    print("Programa terminado.")


if __name__ == "__main__":
    ejecutar_consultas_bme680()
