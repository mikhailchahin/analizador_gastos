"""Funciones para crear y guardar los gráficos del análisis."""

import logging
from pathlib import Path

import matplotlib.pyplot as plt


def generar_graficos(gastos, carpeta, filtro=None):
    """Guarda gráficos por categoría y por mes, y devuelve sus rutas."""
    carpeta = Path(carpeta)
    carpeta.mkdir(parents=True, exist_ok=True)
    rutas = []
    sufijo_titulo = f" ({filtro})" if filtro else ""

    totales_categoria = gastos.groupby("categoria")["importe"].sum().sort_values()
    figura, eje = plt.subplots(figsize=(9, 5))
    totales_categoria.plot(kind="barh", ax=eje, color="steelblue")
    eje.set_title(f"Gastos totales por categoría{sufijo_titulo}")
    eje.set_xlabel("Importe")
    eje.set_ylabel("Categoría")
    figura.tight_layout()
    ruta_categoria = carpeta / "gastos_por_categoria.png"
    figura.savefig(ruta_categoria)
    plt.close(figura)
    rutas.append(ruta_categoria)
    logging.info("Se generó el gráfico %s", ruta_categoria.name)

    gastos_por_mes = gastos.set_index("fecha").resample("MS")["importe"].sum()
    figura, eje = plt.subplots(figsize=(9, 5))
    gastos_por_mes.plot(kind="line", marker="o", ax=eje, color="darkorange")
    eje.set_title(f"Evolución mensual de los gastos{sufijo_titulo}")
    eje.set_xlabel("Mes")
    eje.set_ylabel("Importe")
    figura.tight_layout()
    ruta_mensual = carpeta / "gastos_por_mes.png"
    figura.savefig(ruta_mensual)
    plt.close(figura)
    rutas.append(ruta_mensual)
    logging.info("Se generó el gráfico %s", ruta_mensual.name)

    return rutas
