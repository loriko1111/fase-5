
# Universidad Nacional Abierta y a Distancia - UNAD
# Fundamentos de programacion 
# Evaluacion FINAL PAO - problema 2

def calcular_precio_final(categoria, precio_base, categoria_objetivo, umbral_precio):
    """aplica un 15% de descuento si el producto es de la categoria objetivo y su precio base es mayor al umbral de precio"""
    if categoria == categoria_objetivo and precio_base > umbral_precio:
        descuento = precio_base * 0.15
        precio_final = precio_base - descuento
        return precio_final
    else:
        return precio_base

#
def main():
    # matriz de productos
    menu = [
        ["Carne a la parrilla", "Carnes", 45000],
        ["Pollo al horno", "Carnes", 28000],
        ["Res con papas", "Carnes", 35000],

        ["Salmon al ajillo", "Pescados", 30000],
        ["Sushi", "Pescados", 28000],

        ["Ensalada de frutas", "Postres", 15000],
        ["Torta de chocolate", "Postres", 30000],
        ["Helado de vainilla", "Postres", 18000],

        ["limonada de fresa", "Bebidas", 10000],
        ["limonada de maracuya", "Bebidas", 12000],
    ]

    #definir la categoria y el umbral de precio
    categoria_promocion = ("Carnes"),("Postres")
    umbral_precio = 28000
    print("==== INFORME DE PROMOCIONES ====")

    print(f"promocion: 15% de descuento en productos de la categoria '{categoria_promocion}' con precio mayor a" 
      f" ${umbral_precio:,.0f}\n") 
    
    print("==== MENU DE PRODUCTOS ====")
    print(f"{'Producto':<25} {'Categoria':<15} {'Precio Base':<15} {'Precio Final':<15}")
    print("-" * 60)

    for producto in menu:

        nombre = producto[0]
        categoria = producto[1]
        precio_base = producto[2]

        precio_final = calcular_precio_final(categoria, precio_base, categoria_promocion, umbral_precio)
        print(f"{nombre:<25} {categoria:<14} ${precio_base:<14,.0f} ${precio_final:<14,.0f}")

if __name__ == "__main__":
    main()