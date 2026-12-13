# Analizador de gastos personales

Programa de consola para explorar un conjunto ficticio de gastos personales. Permite consultar totales y estadísticas, filtrar por categoría o mes, generar gráficos y guardar un resumen JSON.

## Requisitos

- Python 3.10 o superior
- pandas
- matplotlib

## Preparar el entorno

Desde esta carpeta, crear un entorno virtual si todavía no tenés uno:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

Con el entorno virtual activo, instalar las dependencias:

```powershell
python -m pip install -r requirements.txt
```

Si ya tenés un entorno virtual para el proyecto, activalo y omití el primer comando.

## Ejecutar

```powershell
python main.py
```

## Opciones del menú

| Opción | Acción |
| --- | --- |
| 1 | Carga el CSV y valida sus columnas y registros. |
| 2 | Muestra la cantidad de gastos, el total y las categorías. |
| 3 | Calcula total, promedio y cantidad por categoría. |
| 4 | Filtra por el nombre de una categoría o por número de mes (1 a 12). |
| 5 | Genera gráficos con los resultados filtrados, o con todos los gastos si no se aplicó un filtro. |
| 6 | Guarda el resumen JSON y finaliza el programa. |

## Archivos generados

- `graficos/gastos_por_categoria*.png`: total por categoría.
- `graficos/gastos_por_mes*.png`: evolución mensual.
- `resumen.json`: cantidad de registros, total y estadísticas por categoría.
- `analisis.log`: acciones y errores del programa.

## Estructura del proyecto

- `main.py`: punto de entrada y configuración del registro.
- `configuracion.py`: rutas del proyecto y configuración de logging.
- `menu.py`: interacción con la persona usuaria y flujo de opciones.
- `analisis.py`: carga, validación, estadísticas, filtros y exportación JSON.
- `graficos.py`: funciones independientes para cada gráfico.
- `data/gastos.csv`: conjunto sintético de ejemplo.
- `requirements.txt`: dependencias externas.

## Datos de ejemplo

El CSV contiene 150 registros sintéticos de 2025 y seis columnas: `id`, `fecha`, `categoria`, `descripcion`, `importe` y `medio_pago`. No corresponde a movimientos de una persona real.

En este conjunto de ejemplo, el total es $6.962.293,81. Transporte es la categoría con mayor gasto acumulado: $1.231.003,28. Estos valores describen solamente los datos ficticios incluidos en el proyecto.

## Historial de cambios

Los commits registran cambios concretos en los archivos del proyecto; ejecutar opciones del menú no crea commits. Para guardar un cambio:

```powershell
git add .
git commit -m "describir el cambio"
```

Al subir el repositorio a GitHub con `git push`, se publica también el historial de commits que ya existe localmente.
