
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

# ==================================================
# DICCIONARIO CORREGIDO
# ==================================================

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

# Verificacion del diccionario
print("Diccionario MPU6050 corregido:")
print(registro_mpu)
print("Cantidad de registros:", len(registro_mpu))
