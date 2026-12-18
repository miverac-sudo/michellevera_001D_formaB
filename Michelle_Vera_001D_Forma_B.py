6
def validar_texto_no_vacio (genero):
    return len(genero.strip()) > 0

def validar_copias(copias):
    return int(copias) > 0

def copias_genero(albumes, catalogo, genero):
    catalogo_n = catalogo.strip().lower()
    total = 0
    for codigo in albumes:
        catalogo_producto = albumes [codigo][1].strip().lower()
        if catalogo_producto == catalogo_n:
            total = catalogo [codigo][1]
        print(f"El total acumulado disponible es de: {total}")  

def busqueda_precio (albumes, catalogo, p_min, p_max):
    coincidencias = []
    for albumes in catalogo:
        precio = [albumes][0]
        catalogo = [albumes][1]
        if p_min <= precio <= p_max and catalogo > 0:
            coincidencias.append(f"{catalogo[albumes][0]}--{albumes}")
    if len(coincidencias) > 0:
        coincidencias.sort()
        for catalogo in coincidencias:
            print(catalogo)
    else:
        print("No hay álbumes en ese rango de precios") 

def buscar_codigo (albumes, codigo):
    codigo_ac = codigo.strip().upper()
    for codigo in albumes:
        if codigo.upper() == codigo_ac:
            return True
    return False

def obtener_precio_nuevo(codigo, albumes):
    codigo_n = codigo.strip().upper()
    for codigo in albumes:
        if codigo.upper() == codigo_n:
            return None

def actualizar_precio (catalogo, codigo, nuevo_precio):
    if buscar_codigo(codigo, albumes):
        nuevo_precio = nuevo_precio(codigo, albumes)
        albumes = [nuevo_precio] [1] == nuevo_precio
        return True
    return False

def agregar_album (codigo, albumes, catalogo, titulo, artista, genero, lanzamiento):
    if buscar_codigo(codigo, catalogo):
        return False
    codigo_nuevo = codigo.strip().upper()
    catalogo [codigo_nuevo]=[albumes.strip(), titulo.strip(), artista.strip(), genero.strip]
    albumes [codigo_nuevo]=[lanzamiento]
    return True

def eliminar_album (albumes, catalogo, codigo):
    if buscar_codigo(codigo, catalogo):
        nuevo_album = agregar_album(codigo, catalogo)
        del catalogo [nuevo_album]
        del albumes [nuevo_album]
        return True
    return False

def mostrar_menu():
    print ("==========MENÚ PRINCIPAL==========")
    print("1. Copias por género")
    print("2. Búsqueda de álbumes por rango de precio")
    print("3. Actualizar precio de álbum")
    print("4. Agregar álbum")
    print("5. Eliminar álbum")
    print("6. Salir")
def leer_opcion ():
    while True:
        try:
            opcion = int(input("Ingrese opcion: "))
            if 1 <= opcion <= 6:
                return opcion
            print("Debe ser una opcion valida")
        except ValueError:
            print("Debe ingresar una opcion valida")

def main():
    albumes = {
        "AL001": ["Tierra y Mar", "Los porteños", "rock", 2018, "SonidoSur", True],
        "AL002": ["Noche Eterna", "Dark Room", "metal", 2020, "NightLabel", False],
        "AL003": ["Pop Hits 2022", "Varios", "pop", 2022, "GlobalBeats", False],
        "AL004": ["Alma Latina", "C.Reyes", "salsa", 2019, "RitmoVivo", True],
        "AL005": ["Jazz en casa", "The Blue Trio", "jazz", 2021, "BlueNote", False],
        "AL006": ["Electronica 5.0", "DJ phantom", "electronica", 2023, "WaveSound", False]

    }
    catalogo = {
        "AL001": [9990, 8],
        "AL002": [11990, 0],
        "AL003": [7990, 15],
        "AL004": [9990, 4],
        "AL005": [13990, 2],
        "AL006": [8990, 7]
    }
    opcion = 0
    while opcion != 6:
        mostrar_menu()
        opcion = leer_opcion()
        if opcion == 1:
            genero = input("Ingrese género a consultar: ")
            copias_genero (albumes, genero, catalogo)
        elif opcion == 2:
            while True:
                try:
                    p_min = int(input("Ingrese precio mínimo: "))
                    p_max = int(input("Ingrese precio máximo: "))
                    if p_min < 0 or p_max < 0 or p_min > p_max:
                        print("Error debe ingresar valores validos")
                    else:
                        break
                except ValueError:
                    print("Error debe ingresar valores validos")
            busqueda_precio (albumes, catalogo, p_min, p_max)
        elif opcion == 3:
            codigo = input("Ingrese código del álbum: ")
            while True:
                nuevo_precio = float(input("Ingrese nuevo precio: "))
                break
            print("El precio debe ser mayor a 0")
            if actualizar_precio(catalogo, codigo, nuevo_precio):
                print("Precio actualizado")
            else:
                print("El codigo no existe")
        elif opcion == 4:
            codigo = input("Ingres el código del álbum: ")
            titulo = input("Ingrese el título: ")
            artista = input("Ingrese artista: ")
            genero = input("Ingrese género: ")
            lanzamiento = input("Ingrese año de lanzamiento: ")
            sello = input("Ingrese sello discografico: ")
            nacional = input("¿Es nacional?(s/n): ")
            datos_validos = True
            if not validar_texto_no_vacio(codigo):
                print("El codigo no puede estar vacio")
            if not validar_texto_no_vacio(titulo):
                print("El titulo no puede estar vacio")
            if not validar_texto_no_vacio(artista):
                print("El artista no puede estar vacio")
            if not validar_texto_no_vacio(genero):
                print("El genero no puede estar vacio")
            if not validar_copias(lanzamiento):
                print("No puede estar vacio el año de lanzamiento")
            if not validar_texto_no_vacio(sello):
                print("El sello discografico no puede estar vacio")
            if not validar_texto_no_vacio(nacional):
                print("No puede estar vacio")
            datos_validos = False
            if datos_validos:
                if buscar_codigo(codigo, copias):
                    print("Ya existe el codigo")
                else:
                    codigo = input("Ingrese el codigo")
                    copias = int(input("ingrese copias"))
            if agregar_album (albumes, catalogo, titulo, artista, genero, lanzamiento):
                print("Album agregado")
            else: 
                print("Ya existe")
        elif opcion == 5:
            codigo = input("Ingrese el codigo: ")
            if eliminar_album(albumes, catalogo, codigo):
                print("Producto eliminado")
            else:
                print("El codigo no existe")
        elif opcion == 6:
            print("Programa Finalizado")
main()




