"""Funciones para crear y guardar los gráficos del análisis."""

import logging
import re
import unicodedata
from pathlib import Path

import matplotlib.pyplot as plt


def graficar_gastos_por_categoria(gastos, carpeta, filtro=None):
    """Guarda un gráfico de barras con los gastos por categoría."""
    carpeta = Path(carpeta)
    carpeta.mkdir(parents=True, exist_ok=True)
    sufijo = f" ({filtro})" if filtro else ""
    nombre_filtro = _normalizar_filtro(filtro)

    totales = gastos.groupby("categoria")["importe"].sum().sort_values()
    figura, eje = plt.subplots(figsize=(9, 5))
    totales.plot(kind="barh", ax=eje, color="steelblue")
    eje.set_title(f"Gastos totales por categoría{sufijo}")
    eje.set_xlabel("Importe")
    eje.set_ylabel("Categoría")
    figura.tight_layout()

    nombre_archivo = "gastos_por_categoria"
    if nombre_filtro:
        nombre_archivo += f"_{nombre_filtro}"
    ruta = carpeta / f"{nombre_archivo}.png"
    figura.savefig(ruta)
    plt.close(figura)
    logging.info("Se generó el gráfico %s", ruta.name)
    return ruta


def graficar_evolucion_mensual(gastos, carpeta, filtro=None):
    """Guarda un gráfico de líneas con los gastos agrupados por mes."""
    carpeta = Path(carpeta)
    carpeta.mkdir(parents=True, exist_ok=True)
    sufijo = f" ({filtro})" if filtro else ""
    nombre_filtro = _normalizar_filtro(filtro)

    por_mes = gastos.set_index("fecha").resample("MS")["importe"].sum()
    figura, eje = plt.subplots(figsize=(9, 5))
    eje.plot(
        por_mes.index,
        por_mes.values,
        marker="o",
        color="darkorange",
    )
    eje.set_title(f"Evolución mensual de los gastos{sufijo}")
    eje.set_xlabel("Mes")
    eje.set_ylabel("Importe")
    figura.tight_layout()

    nombre_archivo = "gastos_por_mes"
    if nombre_filtro:
        nombre_archivo += f"_{nombre_filtro}"
    ruta = carpeta / f"{nombre_archivo}.png"
    figura.savefig(ruta)
    plt.close(figura)
    logging.info("Se generó el gráfico %s", ruta.name)
    return ruta


def _normalizar_filtro(filtro):
    """Convierte el texto del filtro en un sufijo seguro para el archivo."""
    if not filtro:
        return ""
    texto = unicodedata.normalize("NFKD", filtro.casefold())
    texto = texto.encode("ascii", "ignore").decode("ascii")
    return re.sub(r"[^a-z0-9]+", "_", texto).strip("_")


def generar_graficos(gastos, carpeta, filtro=None):
    """Genera los dos gráficos y devuelve sus rutas."""
    ruta_categoria = graficar_gastos_por_categoria(gastos, carpeta, filtro)
    ruta_mensual = graficar_evolucion_mensual(gastos, carpeta, filtro)
    return [ruta_categoria, ruta_mensual]
