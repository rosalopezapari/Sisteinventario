
def consultar_equipos():
    print("""
        =======================================
        ==== CONSULTAR EQUIPOS REGISTRADOS ====
        =======================================""")
     
    codigo = input("Código del equipo: ")
    marca = input("Marca: ")
    modelo = input("Modelo: ")
    ubicacion = input("Ubicación: ")

    return codigo, marca, modelo, ubicacion


