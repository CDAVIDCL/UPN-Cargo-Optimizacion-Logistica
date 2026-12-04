
"""
Algoritmo de la Mochila 0/1
Técnica: Programación dinámica
Proyecto: UPN Cargo S.A.C.
Evaluación Final - Grupo 6
"""

import time


def resolver_mochila(productos, capacidad):

    if not isinstance(capacidad, int) or capacidad <= 0:
        raise ValueError("La capacidad debe ser un entero positivo.")

    for producto in productos:
        if (
            not isinstance(producto["peso"], int)
            or producto["peso"] <= 0
            or not isinstance(producto["beneficio"], int)
            or producto["beneficio"] <= 0
        ):
            raise ValueError("Peso y beneficio deben ser enteros positivos.")

    inicio = time.perf_counter()

    n = len(productos)

    # Crear la matriz de programación dinámica
    dp = [
        [0] * (capacidad + 1)
        for _ in range(n + 1)
    ]

    operaciones = 0

    # Construir las soluciones de los subproblemas
    for i in range(1, n + 1):

        peso = productos[i - 1]["peso"]
        beneficio = productos[i - 1]["beneficio"]

        for w in range(capacidad + 1):

            operaciones += 1

            if peso <= w:

                incluir = beneficio + dp[i - 1][w - peso]
                excluir = dp[i - 1][w]

                dp[i][w] = max(incluir, excluir)

            else:

                dp[i][w] = dp[i - 1][w]

    # Recuperar los productos seleccionados
    seleccionados = []
    w = capacidad

    for i in range(n, 0, -1):

        if dp[i][w] != dp[i - 1][w]:

            producto = productos[i - 1]

            seleccionados.append(producto)

            w -= producto["peso"]

    seleccionados.reverse()

    peso_total = sum(
        p["peso"] for p in seleccionados
    )

    beneficio_total = dp[n][capacidad]

    tiempo = time.perf_counter() - inicio

    return {
        "seleccionados": seleccionados,
        "peso_total": peso_total,
        "beneficio_total": beneficio_total,
        "capacidad": capacidad,
        "capacidad_restante": capacidad - peso_total,
        "utilizacion": peso_total / capacidad * 100,
        "matriz": dp,
        "operaciones": operaciones,
        "tiempo": tiempo
    }


# Prueba independiente del algoritmo
if __name__ == "__main__":

    productos = [
        {"nombre": "Laptops", "peso": 40, "beneficio": 800},
        {"nombre": "Monitores", "peso": 30, "beneficio": 450},
        {"nombre": "Impresoras", "peso": 50, "beneficio": 900},
        {"nombre": "Accesorios", "peso": 20, "beneficio": 350},
        {"nombre": "Tablets", "peso": 10, "beneficio": 250}
    ]

    resultado = resolver_mochila(productos, 100)

    print("=" * 50)
    print("UPN CARGO S.A.C.")
    print("OPTIMIZACION DE CARGA - MOCHILA 0/1")
    print("=" * 50)

    print("\nMercancias seleccionadas:")

    for producto in resultado["seleccionados"]:

        print(
            f'{producto["nombre"]} | '
            f'{producto["peso"]} kg | '
            f'S/ {producto["beneficio"]}'
        )

    print(f'\nCapacidad: {resultado["capacidad"]} kg')
    print(f'Peso total: {resultado["peso_total"]} kg')
    print(f'Beneficio maximo: S/ {resultado["beneficio_total"]}')
    print(f'Capacidad restante: {resultado["capacidad_restante"]} kg')
    print(f'Utilizacion: {resultado["utilizacion"]:.2f}%')
    print(f'Operaciones: {resultado["operaciones"]}')
    print(f'Tiempo: {resultado["tiempo"]:.6f} segundos')
