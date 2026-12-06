
# ==================================================
# TAREA 3 - ESCENARIO 2
# Mapeo de Datasheets a Diccionarios
# Sensor MPU6050
# Estudiante: Cielo Ruiz
# ==================================================

# CODIGO ORIGINAL (ROTO)
# Se conserva como texto para documentar la auditoria.

codigo_original = """
registro_mpu = {

    "0x3B": {"register_name": "ACCEL_XOUT_H", "bit_mask": 0xFF,
             "sampling_rate": 1000},

    "0x3B": {"register_name": "ACCEL_YOUT_H"},

    "0x3D": "register_name": "ACCEL_YOUT_L", "bit_mask": 0xE0,
             "sampling_rate": 1000,

    "0x6B": {"register_name": "PWR_MGMT_1", "bit_mask": [0x00, 0x40],
             "sampling_rate": "100Hz"}

}
"""


# Funcion para obtener los registros del sensor
def obtener_registros_mpu():

    registro_mpu = {

        "0x3B": {
            "register_name": "ACCEL_XOUT_H",
            "bit_mask": 0xFF,
            "sampling_rate": 1000
        },

        "0x3D": {
            "register_name": "ACCEL_YOUT_H",
            "bit_mask": 0xFF,
            "sampling_rate": 1000
        },

        "0x6B": {
            "register_name": "PWR_MGMT_1",
            "bit_mask": 0x40,
            "sampling_rate": 100
        }

    }

    return registro_mpu


# Funcion para mostrar los registros
def mostrar_registros_mpu():

    registros = obtener_registros_mpu()

    print("\n=== CONFIGURACION SENSOR MPU6050 ===")

    for direccion, datos in registros.items():

        print("\nDireccion:", direccion)
        print("Nombre:", datos["register_name"])
        print("Mascara:", hex(datos["bit_mask"]))
        print("Frecuencia:", datos["sampling_rate"], "Hz")

    print("\nCantidad de registros:", len(registros))


if __name__ == "__main__":
    mostrar_registros_mpu()
