# =====================================================
# Problema 2: Aplicación de promociones en el menú 
# de un restaurante
# Fundamentos de Programación — Código: 213022
# Estudiante: Yair Santiago Perdomo Rojas
# Grupo: 213022_786
# =====================================================

# --------------------------
# 1. Datos de entrada: Matriz del menú
# --------------------------
menu = [
    ["Hamburguesa", "Platos fuertes", 28000],
    ["Ensalada César", "Ensaladas", 18000],
    ["Pizza personal", "Platos fuertes", 32000],
    ["Sopa de verduras", "Sopas", 12000],
    ["Refresco grande", "Bebidas", 8000],
    ["Postre de chocolate", "Postres", 15000]
]

# --------------------------
# 2. Parámetros de la promoción
# --------------------------
categoria_objetivo = "Platos fuertes"
umbral_precio = 25000
descuento = 0.15  # 15%

# --------------------------
# 3. Módulo: Función que calcula el precio final
# --------------------------
def calcular_precio_final(precio_base, categoria_producto):
    """
    Recibe el precio base y la categoría de un producto.
    Retorna el precio final aplicando el descuento si 
    se cumplen las dos condiciones.
    """
    if categoria_producto == categoria_objetivo and precio_base > umbral_precio:
        monto_descuento = precio_base * descuento
        return precio_base - monto_descuento
    else:
        return precio_base

# --------------------------
# 4. Salida: Informe completo
# --------------------------
print("=" * 60)
print("            INFORME DE PRECIOS Y PROMOCIONES")
print("=" * 60)
print(f"Categoría con descuento: {categoria_objetivo}")
print(f"Aplica a productos con precio mayor a ${umbral_precio:,}")
print(f"Descuento aplicable: {int(descuento * 100)}%")
print("-" * 60)
print(f"{'Producto':<22} {'Categoría':<18} {'Precio Base':>12} {'Precio Final':>14}")
print("-" * 60)

# Recorrer la matriz y mostrar resultados
for producto in menu:
    nombre, categoria, precio_base = producto
    precio_final = calcular_precio_final(precio_base, categoria)
    print(f"{nombre:<22} {categoria:<18} ${precio_base:>10,.0f} ${precio_final:>12,.0f}")

print("=" * 60)
