
def consultar_incidencias():
    print("""
    ==========================================
    ==== CONSULTAR INCIDENCIAS DEL EQUIPO ====
    ==========================================""")
    codigo = input("Código del equipo: ")
    descripcion = input("Descripción de la incidencia: ")
    fecha = input("Fecha: ")
    estado = input("Estado: ")

    return codigo, descripcion, fecha, estado


