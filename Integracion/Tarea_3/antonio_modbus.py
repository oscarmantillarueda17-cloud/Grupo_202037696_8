
# ESCENARIO: Configuracion de comunicacion Modbus
# Integrante: Antonio

def obtener_configuracion_modbus():

    modbus_tuf = {
        "0x01": {
            "unit": "m3/h",
            "multiplier": 0.1,
            "modbus_type": "Holding"
        },
        "0x03": {
            "unit": "m/s",
            "multiplier": 0.01,
            "modbus_type": "Input"
        },
        "0x09": {
            "unit": "m3",
            "multiplier": 1.0,
            "modbus_type": "Holding"
        }
    }

    return modbus_tuf


def mostrar_configuracion_modbus():

    configuracion = obtener_configuracion_modbus()

    print("\n=== CONFIGURACION MODBUS ===")

    for direccion, datos in configuracion.items():

        print("\nRegistro:", direccion)
        print("Unidad:", datos["unit"])
        print("Multiplicador:", datos["multiplier"])
        print("Tipo:", datos["modbus_type"])


if __name__ == "__main__":
    mostrar_configuracion_modbus()
