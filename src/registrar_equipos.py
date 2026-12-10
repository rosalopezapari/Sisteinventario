
def registrar_equipos():
    print("""
    ======================================
    ==== REGISTRA LOS DATOS DEL EQUIPO ===
    ======================================""")

    codigo = input("Código: ")
    marca = input("Marca: ")
    modelo = input("Modelo: ")
    serie = input("Número de serie: ")

    return codigo, marca, modelo, serie


equipo = registrar_equipos()

print("--- EQUIPO REGISTRADO ---")
print("Código:", equipo[0])
print("Marca:", equipo[1])
print("Modelo:", equipo[2])
print("Serie:", equipo[3])
