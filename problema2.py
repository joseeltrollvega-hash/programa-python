# =========================================
# FASE 5 - EVALUACIÓN FINAL POA
# Curso: Fundamentos de Programación
# Problema 2
# =========================================

# Matriz de productos
menu = [
    ["Hamburguesa", "Comida Rapida", 25000],
    ["Pizza", "Comida Rapida", 32000],
    ["Ensalada Cesar", "Saludable", 18000],
    ["Jugo Natural", "Bebida", 12000],
    ["Pasta Alfredo", "Italiana", 28000],
    ["Lasagna", "Italiana", 35000]
]

# Categoria objetivo y umbral
categoria_objetivo = "Italiana"
umbral_precio = 25000

# Funcion para calcular precio final
def calcular_precio_final(categoria, precio_base):

    if categoria == categoria_objetivo and precio_base > umbral_precio:
        descuento = precio_base * 0.15
        precio_final = precio_base - descuento
    else:
        precio_final = precio_base

    return precio_final


# Encabezado
print("=" * 60)
print("PROMOCIONES DEL MENU")
print("=" * 60)

# Recorrido de la matriz
for producto in menu:

    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    precio_final = calcular_precio_final(categoria, precio_base)

    print(f"Producto: {nombre}")
    print(f"Categoria: {categoria}")
    print(f"Precio base: ${precio_base:,.0f}")
    print(f"Precio final: ${precio_final:,.0f}")
    print("-" * 60)