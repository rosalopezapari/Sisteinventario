
def consultar_historial_asignaciones():
    print("""
    ========================================
    ==== CONSULTAR HISTORIAL DEL EQUIPO ====
    ========================================""")
    codigo = input("Código del equipo: ")
    responsable = input("Nombre del responsable: ")
    ubicacion = input("Ubicación: ")
    fecha = input("Fecha de asignación: ")

    return codigo, responsable, ubicacion, fecha


