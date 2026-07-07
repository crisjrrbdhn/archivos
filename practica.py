#Funciones guia examen


autos = {
    'A001' : ['Toyota','Corolla',2010,5],
    'A002' : ['Ford', 'Ranger',2019,4],
    'A003' : ['Chevrolet', 'Spark',2022,4],
    'A004' : ['Suzuki', 'Aerio',2005,4],
    'A005' : ['Toyota','Yaris',2015,5],
    'A006' : ['Chevrolet', 'Impala',1950,1],
    'A007' : ['Chevrolet', 'Impala',1958,1],
}

operaciones = {
    'A001' : ['01-01-2024','12-12-2025'],
    'A002' : ['07-08-2024','12-10-2025'],
    'A003' : ['09-01-2025','Pendiente'],
    'A004' : ['24-03-2025','Pendiente'],
    'A005' : ['24-03-2024','24-07-2024'],
    'A006' : ['24-03-2024','24-09-2024'],
    'A007' : ['24-03-2024','24-09-2025'],
}

# Buscar los datos de un auto por codigo
def buscarAuto(dic, busca):
    if busca in dic:
        print(dic[busca])
    else:
        print("El codigo del auto no existe")

# mostrar todos los autos
def mostarAutos(dic):
    for codigo, values in dic.items():
        print(f"{codigo}.- {values}")

# funcion para ingresar vehiculo
def creAuto(dic):
    marca=input("Ingrese la marca: ")
    modelo=input("Ingrese el modelo: ")
    anio=int(input("Ingrese el año: "))
    ranking=int(input("Ingrese el ranking: "))
    codigo=input("Ingrese el codigo: ")
    dic[codigo]=[marca,modelo,anio,ranking]

# Ejercicio 1
def autos_vendidos_por_marca(dic, marca):
    total = 0
    for id_auto, datos in dic.items():
        if datos[0].lower() == marca.lower():
            if operaciones[id_auto][1] != 'Pendiente':
                total += 1
    print(f'El número total de autos vendidos de la marca {marca.upper()} es {total}')

autos_vendidos_por_marca(autos,"Chevrolet")

# Ejercicio 2
def busqueda_por_anio(anio_min, anio_max):
    elementos_encontrados = []

    for id_auto, datos in autos.items():
        marca = datos[0]
        modelo = datos[1]
        anio = datos[2]
        if anio_min <= anio <= anio_max:
            if operaciones[id_auto][1] == 'Pendiente':
                elementos_encontrados.append(f'{marca} {modelo} -- {id_auto}')
    if elementos_encontrados:
        elementos_encontrados.sort()
        print(elementos_encontrados)
    else:
        print('No se han encontrado elementos')

## MAIN
#test busqueda_por_anio
while True:
    try:
        anio_inicio = int(input('Ingrese en año de inicio de la búsqueda: '))
        anio_termino = int(input('Ingrese en año de término de la búsqueda: '))
        busqueda_por_anio(anio_inicio,anio_termino)
        break
    except:
        print('Los años ingresados deben ser número enteros')

# Ejercicio 3
def actualizar_fecha_venta(id_auto, nueva_fecha):
    if id_auto in operaciones:
        operaciones[id_auto][1] = nueva_fecha
        return True
    return False

while True:
    id_auto = input("Ingrese el ID del auto: ")
    nueva_fecha = input("Ingrese la nueva fecha de venta: ")
    if actualizar_fecha_venta(id_auto, nueva_fecha):
        print("Venta actualizada con éxito")
    else:
        print("El identificador no existe")
    continuar = input("¿Desea actualizar otro vehículo (s/n)? ")
    if continuar != 's':
        break

# Ejercicio 4
def validar_id(id_auto):
    return id_auto.strip() != '' and id_auto not in autos

def validar_texto(texto):
    return texto.strip() != ''

def validar_anio(anio):
    return anio.isdigit() and int(anio) > 1900

def validar_ranking(ranking):
    return ranking.isdigit() and 1 <= int(ranking) <= 5

def agregar_auto():
    id_auto = input("Ingrese el ID: ")
    if not validar_id(id_auto):
        print("ID inválido o ya existe"); return
    marca = input("Ingrese la marca: ")
    if not validar_texto(marca):
        print("Marca inválida"); return
    modelo = input("Ingrese el modelo: ")
    if not validar_texto(modelo):
        print("Modelo inválido"); return
    anio = input("Ingrese el año: ")
    if not validar_anio(anio):
        print("Año inválido"); return
    ranking = input("Ingrese el ranking (1-5): ")
    if not validar_ranking(ranking):
        print("Ranking inválido"); return
    fecha_ingreso = input("Ingrese fecha de ingreso: ")
    fecha_venta = input("Ingrese fecha de venta o 'Pendiente': ")
    autos[id_auto] = [marca, modelo, int(anio), int(ranking)]
    operaciones[id_auto] = [fecha_ingreso, fecha_venta]
    print("Auto agregado con éxito")

agregar_auto()

# Ejercicio 5
def eliminar_auto(id_auto):
    if id_auto in autos:
        del autos[id_auto]
        del operaciones[id_auto]
        return True
    return False

id_auto = input("Ingrese el ID del auto a eliminar: ")
if eliminar_auto(id_auto):
    print("Auto eliminado con éxito")
else:
    print("El identificador no existe")




## MAIN - Menú
while True:
    print("AUTOMOTORA")
    print("1. Buscar auto por codigo")
    print("2. Mostrar todos los autos")
    print("3. Autos vendidos por marca")
    print("4. Busqueda por rango de año")
    print("5. Actualizar fecha de venta")
    print("6. Agregar nuevo auto")
    print("7. Eliminar auto")
    print("8. Salir")

    opcion = input("Ingrese una opcion: ")

    if opcion == '1':
        car = input("Ingrese el codigo del auto a buscar: ")
        buscarAuto(autos, car)

    elif opcion == '2':
        mostarAutos(autos)

    elif opcion == '3':
        marca = input("Ingrese la marca a buscar: ")
        autos_vendidos_por_marca(autos, marca)

    elif opcion == '4':
        while True:
            try:
                anio_inicio = int(input('Ingrese el año de inicio: '))
                anio_termino = int(input('Ingrese el año de término: '))
                busqueda_por_anio(anio_inicio, anio_termino)
                break
            except:
                print('Los años ingresados deben ser número enteros')

    elif opcion == '5':
        while True:
            id_auto = input("Ingrese el ID del auto: ")
            nueva_fecha = input("Ingrese la nueva fecha de venta: ")
            if actualizar_fecha_venta(id_auto, nueva_fecha):
                print("Venta actualizada con éxito")
            else:
                print("El identificador no existe")
            continuar = input("¿Desea actualizar otro vehículo (s/n)? ")
            if continuar != 's':
                break

    elif opcion == '6':
        agregar_auto()

    elif opcion == '7':
        id_auto = input("Ingrese el ID del auto a eliminar: ")
        if eliminar_auto(id_auto):
            print("Auto eliminado con éxito")
        else:
            print("El identificador no existe")

    elif opcion == '8':
        print("Hasta luego!")
        break

    else:
        print("Opcion no válida")