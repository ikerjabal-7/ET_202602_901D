CATEGORIAS_VALIDAS = ["cardiología", "imagenología", "cirugia"]

def leer_opcion():
    while True:
        try:
            opcion = int(input("Ingrese opción: "))
            if 1 <= opcion <= 6:
                return opcion
            print("Error: ingrese un número entre 1 y 6.")
        except ValueError:
            print("Error: debe ingresar un número entero.")

def buscar_codigo(diccionario, codigo):
    for clave in diccionario:
        if clave == codigo:
            return True
    return False

def leer_texto_no_vacio(mensaje):
    while True:
        texto = input(mensaje).strip()
        if texto != "":
            return texto
        print("Error: el texto no puede estar vacío.")

def leer_categoria(mensaje):
    while True:
        cat = input(mensaje).strip().lower()
        if cat in CATEGORIAS_VALIDAS:
            return cat
        print("Error: categoría inválida (cardiología, imagenología o periferico).")


print("===MENÚ PRINCIPAL===")
print("1. Unidades por área")
print("2. Búsqueda de equipos por rango de precio")
print("3. Actualizar precio de equipo")
print("4. Agregar equipo")
print("5. Eliminar equipo")
print("6. Salir")
print("====================")

