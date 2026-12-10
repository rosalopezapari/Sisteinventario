
def registrar_mantenimiento():
    codigo = input("Código del equipo: ")
    tipo = input("Tipo de mantenimiento: ")
    fecha = input("Fecha: ")
    descripcion = input("Descripción: ")

    return codigo, tipo, fecha, descripcion


mantenimiento = registrar_mantenimiento()

print("--- MANTENIMIENTO REGISTRADO ---")
print("Código:", mantenimiento[0])
print("Tipo:", mantenimiento[1])
print("Fecha:", mantenimiento[2])
print("Descripción:", mantenimiento[3])
