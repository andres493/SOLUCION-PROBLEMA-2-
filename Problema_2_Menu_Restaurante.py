# ============================================
# PROBLEMA 2 - MENÚ DE RESTAURANTE
# Aplicación de promociones
# ============================================

menu = [
    ["Hamburguesa Clásica", "Comidas", 18000],
    ["Pizza Hawaiana", "Comidas", 28000],
    ["Gaseosa", "Bebidas", 5000],
    ["Jugo Natural", "Bebidas", 9000],
    ["Helado", "Postres", 12000],
    ["Cheesecake", "Postres", 18000]
]

categoria_objetivo = "Comidas"
umbral_precio = 20000

def calcular_precio_final(categoria, precio):
    if categoria == categoria_objetivo and precio > umbral_precio:
        return precio - (precio * 0.15)
    return precio

print("=" * 65)
print("        MENÚ DEL RESTAURANTE - PROMOCIÓN 15%")
print("=" * 65)

for producto in menu:
    nombre, categoria, precio_base = producto
    precio_final = calcular_precio_final(categoria, precio_base)

    print(f"Producto      : {nombre}")
    print(f"Categoría     : {categoria}")
    print(f"Precio Base   : ${precio_base:,.0f}")
    print(f"Precio Final  : ${precio_final:,.0f}")
    print("-" * 65)
