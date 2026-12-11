
def registrar_equipos():
    print("""
    =======================================
    ==== REGISTRA LOS DATOS DEL EQUIPO ====
    =======================================""")

    codigo = input("Código: ")
    marca = input("Marca: ")
    modelo = input("Modelo: ")
    serie = input("Número de serie: ")

    return codigo, marca, modelo, serie
