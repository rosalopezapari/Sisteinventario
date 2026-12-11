
def consultar_historial_respaldo():
    print("""
    =========================================
    ==== CONSULTAR HISTORIAL DE RESPALDO ====
    =========================================""")
    fecha = input("Fecha del respaldo: ")
    hora = input("Hora del respaldo: ")
    nombre = input("Nombre del archivo: ")
    estado = input("Estado del respaldo: ")

    return fecha, hora, nombre, estado



