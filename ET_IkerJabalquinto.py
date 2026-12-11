datos_eq = ""
datos_st = ""
categoria = ""
es_inalambrico = ""
equipos = ""
mantenimiento = ""
precio = 0
unidades = 0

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

def leer_s_n_booleano(mensaje):
    while True:
        resp = input(mensaje).strip().lower()
        if resp == "s":
            return True
        if resp == "n":
            return False
        print("Error: ingrese s o n.")

def leer_entero_minimo(mensaje, minimo):
    while True:
        try:
            valor = int(input(mensaje))
            if valor >= minimo:
                return valor
            print(f"Error: debe ser igual o mayor a {minimo}")
        except ValueError:
            print("Error: ingrese un número entero válido")

def unidades_area(equipos, mantenimiento, area):
    area_limpia = area.strip().lower()
    total = 0
    for codigo, datos in equipos.items():
        if datos[1].strip().lower() == area_limpia and codigo in mantenimiento:
            total += mantenimiento[codigo][1]
        print(f"Total de unidades: {total}")

def buscar_por_rango_precio(equipos, mantenimiento):
    while True:
        minimo = leer_entero_minimo("Precio mínimo: ", 0)
        maximo = leer_entero_minimo("Precio máximo: ", 0)
        if minimo <= maximo:
            break
        print("El precio mínimo debe ser mayor o igual a cero y menor o igual al precio máximo")
        encontrados = []
        for codigo, datos_stock, in mantenimiento.items():
            precio = datos_stock[0]
            unidades = datos_stock[1]
            if minimo <= precio <= maximo and unidades > 0 and codigo in equipos:
                nombre = equipos[codigo][0]
                encontrados.append(f"{nombre}-{codigo}")
            encontrados.sort()

            if not encontrados:
                print("No hay equipos con stock en ese rango")
            else:
                for item in encontrados:
                    print(item)
                    
def actualizar_precio(mantenimiento, codigo, nuevo_precio):
    if not buscar_codigo(mantenimiento, codigo):
        return False
    mantenimiento[codigo][0] = nuevo_precio
    return True

def opcion_actualizar_precio(mantenimiento):
    while True:
        codigo = input("Código del equipo: ").strip().upper()
        nuevo_precio = leer_entero_minimo("Nuevo precio: ", 1)
        if actualizar_precio(mantenimiento, codigo, nuevo_precio):
            print("Precio actualizado")
        else:
            print("Error: código no encontrado")
        if not leer_s_n_booleano("¿Desea actualizar otro precio? (s/n): "):
            break
        
def validar_datos_equipo(equipos, mantenimiento, codigo, nuevo_precio):
    print("Precio actualizado")
    if codigo == "" or buscar_codigo(equipos, codigo) or buscar_codigo(mantenimiento, codigo):
        return False
    if len(validar_datos_equipo) != 6 or len(validar_datos_equipo) != 2:
        return False
    
    codigo, nombre, area, marca, clasificacion, requiere_calibracion, proveedor = datos_eq
    costo_revision, unidades_disponibles = datos_st

    textos_ok = all(isinstance(x,str) and x.strip()!= "" for x in[codigo, nombre, area, marca, clasificacion, requiere_calibracion, proveedor])
    cat_ok = isinstance(categoria,str) and categoria.strip().lower()in CATEGORIAS_VALIDAS
    bool_ok = isinstance(es_inalambrico,bool)
    precio_ok = isinstance(precio,int) and not isinstance(precio, bool) and precio > 0
    unidades_ok = isinstance(unidades,int)and not isinstance(unidades, bool) and unidades_disponibles > 0
    return textos_ok and cat_ok and bool_ok and precio_ok and unidades_ok

def registrar_equipo(equipos, mantenimiento, codigo, datos_eq, datos_st):
    if not validar_datos_equipo(equipos, mantenimiento, codigo, datos_eq, datos_st):
        return False
    
codigo, nombre, area, marca, clasificacion, requiere_calibracion, proveedor = datos_eq
costo_revision, unidades_disponibles = datos_st

equipos = {
    "ME001": ["Ecógrafo digital", "imagenologia", "Siemens",
        "avanzado", True, "MedTech"],
    "ME002": ["Monitor ECG", "cardiologia", "Philips", "intermedio",
        False, "CardioSup"],
    "ME003": ["Ventilador UCI", "neumologia", "Drager", "avanzado",
        True, "ClinicPro"],
    "ME004": ["Tensiómetro Digital", "medicina_general", "Omron",
        "basico", False, "MedBasic"],
    "ME005": ["Lámpara Quirúrgica", "cirugia", "Trumpf", "avanzado",
        True, "SurgEquip"],
    "ME006": ["Oxímetro portátil", "medicina_general", "Masimo",
        "basico", False, "MedBasic"],
}

mantenimiento[codigo] = [precio, unidades]

def opcion_agregar_equipo(equipos, mantenimiento):
    while True:
        codigo = input("Ingrese código único: ").strip().upper()
        if codigo == "":
            print("Error: el código no puede estar vacío")
            continue
        if buscar_codigo(equipos, codigo) or buscar_codigo(mantenimiento, codigo):
            print("Error: el código ya existe")
            continue
        
        nombre = leer_texto_no_vacio("Nombre: ")
        categoria = leer_categoria("Categoría(cardiología/imagenología/cirugia): ")
        marca = leer_texto_no_vacio("Marca: ")
        garantia = leer_texto_no_vacio("Garantía: ")
        origen = leer_texto_no_vacio("País de origen: ")
        es_inalambrico = leer_s_n_booleano("¿Es inalambrico?: ")
        precio = leer_entero_minimo("Precio: ",1)
        unidades = leer_entero_minimo("Unidades: ", 0)

        datos_eq = [nombre, categoria, marca, garantia, origen, es_inalambrico]
        datos_st = [precio, unidades]

def eliminar_equipo(equipos, mantenimiento, codigo):
    codigo = codigo.strip().upper()
    if not buscar_codigo(equipos, codigo) or not buscar_codigo(mantenimiento):
        return False
    
print("===MENÚ PRINCIPAL===")
print("1. Unidades por área")
print("2. Búsqueda de equipos por rango de precio")
print("3. Actualizar precio de equipo")
print("4. Agregar equipo")
print("5. Eliminar equipo")
print("6. Salir")
print("====================")

