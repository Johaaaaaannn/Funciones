#Ejercicio 1
def calcular_promedio(lista):
    return sum(lista) / len(lista)

def nota_mas_alta(lista):
    return max(lista)

def nota_mas_baja(lista):
    return min(lista)

notas_clase = [3.5, 4.0, 2.8, 4.5, 3.9]
print("Ejercicio 1")
print("Promedio:", calcular_promedio(notas_clase))
print("Más alta:", nota_mas_alta(notas_clase))
print("Más baja:", nota_mas_baja(notas_clase))


#Ejercicio 2
def estudiantes_aprobados(lista):
    aprobados = []
    for nombre, nota in lista:
        if nota >= 3.0:
            aprobados.append((nombre, nota))
    return aprobados

lista_estudiantes = [
    ("David",     3.5),
    ("Kevin",     2.5),
    ("Alejandro", 4.0),
    ("Nicolas",   1.8),
    ("Johann",    3.0),
    ("Marco",     4.2),
    ("Esteban",   2.9),
]
print("\n Ejercicio 2")
print("Aprobados:", estudiantes_aprobados(lista_estudiantes))


#Ejercicio 3
agenda = {}

def agregar_contacto(nombre, telefono):
    agenda[nombre] = telefono
    print(f"Contacto '{nombre}' agregado.")

def buscar_contacto(nombre):
    if nombre in agenda:
        print(f"{nombre}: {agenda[nombre]}")
    else:
        print(f"'{nombre}' no encontrado.")

def eliminar_contacto(nombre):
    if nombre in agenda:
        del agenda[nombre]
        print(f"Contacto '{nombre}' eliminado.")
    else:
        print(f"'{nombre}' no existe.")

print("\n Ejercicio 3")
agregar_contacto("Johann", "3001234567")
agregar_contacto("David", "3119876543")
buscar_contacto("Johann")
eliminar_contacto("David")
buscar_contacto("David")


#Ejercicio 4
inventario = [
    {"nombre": "Cuaderno", "precio": 3500, "cantidad": 10},
    {"nombre": "Lapiz",    "precio": 800,  "cantidad": 50},
    {"nombre": "Borrador", "precio": 1200, "cantidad": 30},
]

def valor_total_inventario(inv):
    total = 0
    for producto in inv:
        total += producto["precio"] * producto["cantidad"]
    return total

print("\nEjercicio 4")
print("Valor total del inventario: $", valor_total_inventario(inventario))


#Ejercicio 5
def frecuencia_palabras(lista_palabras):
    frecuencia = {}
    for palabra in lista_palabras:
        if palabra in frecuencia:
            frecuencia[palabra] += 1
        else:
            frecuencia[palabra] = 1
    return frecuencia

texto = ["hola", "mundo", "hola", "python", "mundo", "hola"]
print("\nEjercicio 5")
print("Frecuencias:", frecuencia_palabras(texto))


#Ejercicio 6
temperaturas = {
    "Bogotá":    [14, 15, 13, 16, 12, 14, 13],
    "Medellín":  [22, 24, 23, 25, 21, 22, 24],
    "Cartagena": [30, 31, 29, 32, 30, 33, 31],
}

def ciudad_mas_caliente(temps):
    ciudad = max(temps, key=lambda c: max(temps[c]))
    return ciudad, max(temps[ciudad])

def ciudad_mas_fria(temps):
    ciudad = min(temps, key=lambda c: min(temps[c]))
    return ciudad, min(temps[ciudad])

print("\nEjercicio 6")
nombre_ciudad, temp = ciudad_mas_caliente(temperaturas)
print(f"Ciudad más caliente: {nombre_ciudad} ({temp}°C)")
nombre_ciudad, temp = ciudad_mas_fria(temperaturas)
print(f"Ciudad más fría: {nombre_ciudad} ({temp}°C)")


#Ejercicio 7 
rangos = (
    (4.5, 5.0, "A"),
    (4.0, 4.4, "B"),
    (3.0, 3.9, "C"),
    (2.0, 2.9, "D"),
    (0.0, 1.9, "F"),
)

def nota_a_letra(nota):
    for minimo, maximo, letra in rangos:
        if minimo <= nota <= maximo:
            return letra
    return "F"

def reporte_estudiantes(lista):
    for nombre, nota in lista:
        print(f"{nombre}: {nota} → {nota_a_letra(nota)}")

print("\nEjercicio 7")
reporte_estudiantes(lista_estudiantes)


#Ejercicio 8
carrito = []

def agregar_producto(nombre, precio, cantidad):
    carrito.append({"nombre": nombre, "precio": precio, "cantidad": cantidad})

def aplicar_descuento(porcentaje):
    subtotal = sum(p["precio"] * p["cantidad"] for p in carrito)
    descuento = subtotal * (porcentaje / 100)
    return subtotal - descuento

def total_carrito():
    return sum(p["precio"] * p["cantidad"] for p in carrito)

print("\nEjercicio 8")
agregar_producto("Mochila", 85000, 1)
agregar_producto("Lapiceros", 2000, 5)
print("Total sin descuento: $", total_carrito())
print("Total con 10% descuento: $", aplicar_descuento(10))


#Ejercicio 9
def agrupar_por_categoria(lista):
    categorias = {}
    for producto, categoria in lista:
        if categoria not in categorias:
            categorias[categoria] = []
        categorias[categoria].append(producto)
    return categorias

lista_productos = [
    ("Manzana", "Frutas"), ("Pera", "Frutas"),
    ("Leche", "Lácteos"), ("Queso", "Lácteos"),
    ("Pan", "Panadería"), ("Arroz", "Granos"),
]
print("\nEjercicio 9")
print(agrupar_por_categoria(lista_productos))


#Ejercicio 10
candidatos_validos = ["Alejandro", "Nicolas", "Esteban"]
lista_votos = ["Alejandro", "Nicolas", "Alejandro", "Esteban",
               "Nicolas", "Alejandro", "Pepe", "Nicolas",
               "Alejandro", "", "Esteban"]

def contar_votos(votos, validos):
    resultado = {}
    votos_invalidos = 0
    for voto in votos:
        if voto in validos:
            if voto in resultado:
                resultado[voto] += 1
            else:
                resultado[voto] = 1
        else:
            votos_invalidos += 1
    return resultado, votos_invalidos

def ganador(resultado, votos_validos):
    candidato = max(resultado, key=lambda c: resultado[c])
    porcentaje = (resultado[candidato] / votos_validos) * 100
    return candidato, round(porcentaje, 2)

print("\nEjercicio 10")
resultado_votos, cantidad_invalidos = contar_votos(lista_votos, candidatos_validos)
total_validos = sum(resultado_votos.values())
print("Conteo:", resultado_votos)
print("Votos inválidos:", cantidad_invalidos)
nombre_ganador, pct = ganador(resultado_votos, total_validos)
print(f"Ganador: {nombre_ganador} con {pct}%")