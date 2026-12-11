
def registrar_incidencias():
    print("""
    ==========================================
    ==== REGISTRAR INCIDENCIAS DEL EQUIPO ====
    ==========================================""")
    codigo = input("Código del equipo: ")
    descripcion = input("Descripción de la incidencia: ")
    fecha = input("Fecha: ")
    estado = input("Estado de la incidencia: ")

    return codigo, descripcion, fecha, estado


