
"""
Algoritmo de Dijkstra
Tecnica: Teoria de grafos
Proyecto: UPN Cargo S.A.C.
Evaluacion Final - Grupo 6
"""

import heapq
import math
import time


def resolver_dijkstra(grafo, origen, destino):

    if origen not in grafo or destino not in grafo:
        raise ValueError("La ciudad seleccionada no existe.")

    for ciudad, vecinos in grafo.items():
        for vecino, peso in vecinos.items():
            if vecino not in grafo:
                raise ValueError("Existe una ciudad no registrada.")

            if not math.isfinite(peso) or peso < 0:
                raise ValueError("Las distancias deben ser no negativas.")

    inicio = time.perf_counter()

    # Inicializar distancias y predecesores
    distancias = {
        ciudad: math.inf for ciudad in grafo
    }

    anteriores = {
        ciudad: None for ciudad in grafo
    }

    distancias[origen] = 0

    cola = [(0, origen)]

    visitados = set()
    pasos = []

    comparaciones = 0
    actualizaciones = 0

    while cola:

        distancia_actual, ciudad = heapq.heappop(cola)

        if ciudad in visitados:
            continue

        visitados.add(ciudad)

        cambios = []

        # Evaluar conexiones de la ciudad actual
        for vecino, peso in grafo[ciudad].items():

            comparaciones += 1

            nueva_distancia = distancia_actual + peso

            if nueva_distancia < distancias[vecino]:

                distancias[vecino] = nueva_distancia

                anteriores[vecino] = ciudad

                heapq.heappush(
                    cola,
                    (nueva_distancia, vecino)
                )

                actualizaciones += 1

                cambios.append(
                    f"{vecino}: {nueva_distancia} km"
                )

        pasos.append({
            "ciudad": ciudad,
            "distancia": distancia_actual,
            "actualizaciones": cambios,
            "distancias": distancias.copy()
        })

    # Reconstruir la ruta minima
    ruta = []

    if not math.isinf(distancias[destino]):

        actual = destino

        while actual is not None:

            ruta.append(actual)

            actual = anteriores[actual]

        ruta.reverse()

    tiempo = time.perf_counter() - inicio

    return {
        "origen": origen,
        "destino": destino,
        "ruta": ruta,
        "distancia": distancias[destino],
        "distancias": distancias,
        "visitados": len(visitados),
        "comparaciones": comparaciones,
        "actualizaciones": actualizaciones,
        "pasos": pasos,
        "tiempo": tiempo
    }


# Red logistica con distancias simuladas
def crear_grafo_ejemplo():

    return {
        "Lima": {
            "Ica": 300,
            "Ayacucho": 550,
            "Cusco": 1200
        },
        "Ica": {
            "Lima": 300,
            "Ayacucho": 350,
            "Abancay": 750
        },
        "Ayacucho": {
            "Lima": 550,
            "Ica": 350,
            "Abancay": 400,
            "Cusco": 700
        },
        "Abancay": {
            "Ica": 750,
            "Ayacucho": 400,
            "Cusco": 200
        },
        "Cusco": {
            "Lima": 1200,
            "Ayacucho": 700,
            "Abancay": 200
        }
    }


# Prueba independiente
if __name__ == "__main__":

    grafo = crear_grafo_ejemplo()

    resultado = resolver_dijkstra(
        grafo,
        "Lima",
        "Cusco"
    )

    print("=" * 50)
    print("UPN CARGO S.A.C.")
    print("OPTIMIZACION DE RUTAS - DIJKSTRA")
    print("=" * 50)

    print("\nProceso del algoritmo:")

    for i, paso in enumerate(resultado["pasos"], 1):

        print(
            f'\nPaso {i}: {paso["ciudad"]} '
            f'({paso["distancia"]} km)'
        )

        for cambio in paso["actualizaciones"]:
            print(f"  Actualizacion: {cambio}")

    print("\nRESULTADO FINAL")

    print("Origen:", resultado["origen"])
    print("Destino:", resultado["destino"])

    print(
        "Ruta optima:",
        " -> ".join(resultado["ruta"])
    )

    print(f'Distancia minima: {resultado["distancia"]} km')
    print(f'Ciudades visitadas: {resultado["visitados"]}')
    print(f'Comparaciones: {resultado["comparaciones"]}')
    print(f'Actualizaciones: {resultado["actualizaciones"]}')
    print(f'Tiempo: {resultado["tiempo"]:.6f} segundos')

    distancia_directa = grafo["Lima"]["Cusco"]

    ahorro = distancia_directa - resultado["distancia"]

    porcentaje = ahorro / distancia_directa * 100

    print(f"\nDistancia directa: {distancia_directa} km")
    print(f"Ahorro de distancia: {ahorro} km")
    print(f"Reduccion: {porcentaje:.2f}%")
