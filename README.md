# Analizador de gastos personales

Programa de consola para explorar un conjunto de gastos ficticios. Permite consultar totales, obtener estadísticas, filtrar por categoría o mes y generar gráficos.

## Requisitos

- Python 3.10 o superior
- pandas
- matplotlib

## Entorno virtual e instalación

Desde la carpeta del proyecto, crear un entorno virtual si todavía no tenés uno:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

Con el entorno virtual activo, instalar las dependencias:

```powershell
python -m pip install -r requirements.txt
```

Si ya activaste un entorno virtual para este proyecto, no hace falta crear otro.

## Ejecutar

```powershell
python main.py
```

## Opciones del menú

1. Cargar `data/gastos.csv` y validar sus columnas.
2. Ver cantidad de gastos, total y categorías disponibles.
3. Consultar total, promedio y cantidad de gastos por categoría.
4. Filtrar por cualquier categoría del CSV o por número de mes (1 a 12).
5. Crear gráficos. Si antes aplicaste un filtro, los gráficos usan los resultados de ese filtro; de lo contrario usan todos los gastos.
6. Guardar `resumen.json` y salir.

Los gráficos se guardan en `graficos/` como `gastos_por_categoria.png` y `gastos_por_mes.png`. Las acciones del programa se registran en `analisis.log`.

## Datos de ejemplo

`data/gastos.csv` contiene 150 registros sintéticos del año 2025. Son datos ficticios, no representan los movimientos de una persona real. Las columnas son `id`, `fecha`, `categoria`, `descripcion`, `importe` y `medio_pago`.

## Estructura del proyecto

- `main.py`: menú y coordinación del flujo.
- `analisis.py`: lectura, validación, cálculos, filtros y exportación JSON.
- `graficos.py`: creación y guardado de gráficos.
- `data/gastos.csv`: datos sintéticos para probar el programa.
- `requirements.txt`: dependencias externas.
