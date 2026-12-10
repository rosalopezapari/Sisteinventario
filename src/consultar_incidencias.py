
def consultar_incidencias():
    codigo = input("Código del equipo: ")
    descripcion = input("Descripción de la incidencia: ")
    fecha = input("Fecha: ")
    estado = input("Estado: ")

    return codigo, descripcion, fecha, estado


incidencia = consultar_incidencias()

print("--- CONSULTA DE INCIDENCIA ---")
print("Código:", incidencia[0])
print("Descripción:", incidencia[1])
print("Fecha:", incidencia[2])
print("Estado:", incidencia[3])
