
def consultar_equipos():
    codigo = input("Código del equipo: ")
    marca = input("Marca: ")
    modelo = input("Modelo: ")
    ubicacion = input("Ubicación: ")

    return codigo, marca, modelo, ubicacion


equipo = consultar_equipos()

print("--- CONSULTA DE EQUIPO ---")
print("Código:", equipo[0])
print("Marca:", equipo[1])
print("Modelo:", equipo[2])
print("Ubicación:", equipo[3])
