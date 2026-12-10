
def actualizar_estado_equipos():
    codigo = input("Código del equipo: ")
    estado = input("Nuevo estado del equipo: ")

    return codigo, estado


equipo = actualizar_estado_equipos()

print("--- ESTADO ACTUALIZADO ---")
print("Código:", equipo[0])
print("Nuevo estado:", equipo[1])
