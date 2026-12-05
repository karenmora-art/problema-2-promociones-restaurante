# ============================================================
# PROBLEMA 2: SISTEMA DE PROMOCIONES PARA UN RESTAURANTE
# Curso: Fundamentos de Programacion - UNAD
# Estudiante: Karen Julieth Mora Nadad
# ============================================================

# La matriz almacena: [Nombre del producto, Categoria, Precio base]
menu = [
    ["Hamburguesa", "Comidas", 25000],
    ["Pizza", "Comidas", 35000],
    ["Limonada", "Bebidas", 8000],
    ["Jugo natural", "Bebidas", 12000],
    ["Pasta especial", "Comidas", 30000],
    ["Ensalada", "Ensaladas", 18000]
]

# Parametros de la promocion definidos para esta solucion
CATEGORIA_OBJETIVO = "Comidas"
UMBRAL_PRECIO = 20000
PORCENTAJE_DESCUENTO = 0.15


def calcular_precio_final(producto, categoria, precio_base):
    """
    Calcula el precio final de un producto.
    Aplica 15 % de descuento si pertenece a la categoria objetivo
    y su precio base es mayor que el umbral.
    """
    if categoria.lower() == CATEGORIA_OBJETIVO.lower() and precio_base > UMBRAL_PRECIO:
        descuento = precio_base * PORCENTAJE_DESCUENTO
        return precio_base - descuento
    return precio_base


def mostrar_menu_con_promociones():
    """Recorre la matriz y presenta precio base y precio final."""
    print("\n========== MENU DEL RESTAURANTE ==========")
    print(f"{'PRODUCTO':<22}{'PRECIO BASE':>15}{'PRECIO FINAL':>17}")
    print("-" * 54)

    for producto in menu:
        nombre = producto[0]
        categoria = producto[1]
        precio_base = producto[2]

        precio_final = calcular_precio_final(nombre, categoria, precio_base)

        print(f"{nombre:<22}${precio_base:>14,.0f}${precio_final:>16,.0f}")

    print("-" * 54)
    print("Promocion: 15 % en la categoria 'Comidas' para precios")
    print(f"mayores a ${UMBRAL_PRECIO:,.0f}.")


def ejecutar_pruebas():
    """Comprueba casos con descuento y sin descuento."""
    assert calcular_precio_final("Hamburguesa", "Comidas", 25000) == 21250
    assert calcular_precio_final("Limonada", "Bebidas", 8000) == 8000
    assert calcular_precio_final("Ensalada", "Ensaladas", 18000) == 18000
    assert calcular_precio_final("Comida en el limite", "Comidas", 20000) == 20000
    print("Pruebas de verificacion: todas fueron superadas.")


if __name__ == "__main__":
    ejecutar_pruebas()
    mostrar_menu_con_promociones()
