
# UPN Cargo S.A.C.

## Sistema de Optimización de Carga y Rutas

Universidad Privada del Norte (UPN)

Curso: Análisis de Algoritmos y Estrategias de Programación

Evaluación Final - Grupo 6

## Integrantes

- Yazmin Esmeralda Ñaupari Salvador
- Julio Cesar Huaman Ttito
- Cristian David Coaquira Leo
- Abigail Romero Ferrer
- Juan Elias Carlos Argueda

## Descripción del proyecto

Aplicación académica desarrollada en Python para
resolver una problemática de optimización logística
mediante dos técnicas algorítmicas diferentes.

## Técnicas implementadas

### Programación dinámica - Mochila 0/1

Maximiza el beneficio de las mercancías seleccionadas
sin superar la capacidad del vehículo.

### Teoría de grafos - Dijkstra

Determina la ruta de menor distancia entre una ciudad
de origen y una ciudad de destino mediante un grafo
ponderado con distancias no negativas.

## Funcionalidades

- Registro y eliminación de mercancías.
- Configuración de la capacidad del vehículo.
- Selección de origen y destino.
- Optimización de carga y rutas.
- Matriz de programación dinámica.
- Visualización gráfica de la red logística.
- Ejecución paso a paso de Dijkstra.
- Indicadores de rendimiento.
- Validación de entradas incorrectas.
- Interfaz gráfica adaptable.
- Exportación de reportes TXT.

## Tecnologías

- Python 3.14
- Tkinter
- Visual Studio Code
- Git
- GitHub

## Estructura del proyecto

    ProyectoFinal/
    ├── main.py
    ├── algoritmos/
    │   ├── __init__.py
    │   ├── mochila.py
    │   └── dijkstra.py
    ├── evidencias/
    ├── .gitignore
    └── README.md

## Ejecución

Tener instalado Python 3 con soporte para Tkinter.

Ejecutar desde la carpeta principal:

    python main.py

No requiere instalar dependencias externas.

## Resultados de las pruebas

| Capacidad | Beneficio máximo | Distancia mínima |
|-----------|------------------|------------------|
| 60 kg     | S/ 1150          | 600 km           |
| 100 kg    | S/ 1950          | 1150 km          |
| 150 kg    | S/ 2750          | 950 km           |

## Alcance y limitaciones

Los datos y distancias utilizados son simulados
para fines académicos.

Todas las mercancías comparten un mismo destino.
La aplicación optimiza la carga y la distancia por
separado, sin considerar costos de combustible,
tráfico en tiempo real ni múltiples destinos.

## Finalidad académica

Demostrar la aplicación de técnicas algorítmicas
avanzadas para resolver problemas de optimización,
eficiencia y planificación logística.
