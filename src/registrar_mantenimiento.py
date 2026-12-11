
def registrar_mantenimiento():
    print("""
    ============================================
    ==== REGISTRAR MANTENIMIENTO DEL EQUIPO ====
    ============================================""")
    codigo = input("Código del equipo: ")
    tipo = input("Tipo de mantenimiento: ")
    fecha = input("Fecha: ")
    descripcion = input("Descripción: ")

    return codigo, tipo, fecha, descripcion


