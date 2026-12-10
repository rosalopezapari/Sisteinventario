
def registrar_incidencias():
    codigo = input("Código del equipo: ")
    descripcion = input("Descripción de la incidencia: ")
    fecha = input("Fecha: ")
    estado = input("Estado de la incidencia: ")

    return codigo, descripcion, fecha, estado


incidencia = registrar_incidencias()

print("--- INCIDENCIA REGISTRADA ---")
print("Código:", incidencia[0])
print("Descripción:", incidencia[1])
print("Fecha:", incidencia[2])
print("Estado:", incidencia[3])
