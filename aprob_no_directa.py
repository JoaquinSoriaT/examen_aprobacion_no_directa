productos = [
   {"nombre": "Mouse", "precio": 1500},
   {"nombre": "Teclado", "precio": 3000},
   {"nombre": "Monitor", "precio": 25000},
   {"nombre": "Auriculares", "precio": 1800}
]

def productos_precio_mayor_marca(lista: list, numero_maximo: int) -> None: # parametros formales
    """
    muestra los nombres de los productos con mayor valor a la marca dada por parametro
    parametros: lista: lista de diccionarios con los productos y su precio
    numero maximo: numero que tiene que superar el precio para imprimirse
    """
    print(f"los productos con mayor valor que {numero_maximo}")
    print("------------------------------------")

    for i in range(len(lista)):
        if lista[i]["precio"] > numero_maximo:
            print(f"el producto {lista[i]['nombre']} es mayor a la marca")


#invocacion a la funcion
productos_precio_mayor_marca(productos, 5000) # parametros actuales