# Analizador de gastos personales

Programa de consola que analiza un CSV de gastos ficticios. Permite obtener un resumen, calcular estadísticas por categoría, filtrar registros y crear gráficos.

## Requisitos

- Python 3.10 o superior
- pandas
- matplotlib

## Instalación y ejecución

Desde la carpeta del proyecto, crear y activar un entorno virtual:

```bash
python -m venv .venv
```

Windows:

```bash
.venv\Scripts\activate
```

Instalar las dependencias y ejecutar:

```bash
pip install -r requirements.txt
python main.py
```

## Menú

1. Cargar los gastos desde `data/gastos.csv`.
2. Consultar cantidad de registros, total y categorías.
3. Consultar total, promedio y cantidad por categoría.
4. Filtrar por categoría.
5. Crear gráficos por categoría y evolución mensual.
6. Guardar `resumen.json` y salir.

Los gráficos se guardan en `graficos/` y el registro de acciones en `analisis.log`.

## Datos

El archivo `data/gastos.csv` contiene 150 registros sintéticos de ejemplo. No representa movimientos de una persona real.

## Estructura

- `main.py`: menú y coordinación del programa.
- `analisis.py`: carga, validación, cálculos, filtros y exportación JSON.
- `graficos.py`: generación de gráficos.
- `data/gastos.csv`: datos sintéticos de ejemplo.

