"""Funciones para cargar, validar y analizar los gastos."""

import json
import logging
from pathlib import Path

import pandas as pd

COLUMNAS_REQUERIDAS = {"id", "fecha", "categoria", "descripcion", "importe", "medio_pago"}


def cargar_gastos(ruta):
    """Lee un CSV, valida sus columnas y convierte los tipos de datos.

    Args:
        ruta: Ubicación del archivo CSV.

    Returns:
        Un DataFrame limpio o None si el archivo no se puede usar.
    """
    try:
        gastos = pd.read_csv(ruta)
    except FileNotFoundError:
        print("Error: no se encontró el archivo CSV.")
        logging.exception("No se encontró el archivo: %s", ruta)
        return None
    except (pd.errors.ParserError, UnicodeDecodeError):
        print("Error: el CSV tiene un formato inválido.")
        logging.exception("No se pudo leer el CSV: %s", ruta)
        return None

    faltantes = COLUMNAS_REQUERIDAS - set(gastos.columns)
    if faltantes:
        print(f"Error: faltan columnas: {', '.join(sorted(faltantes))}")
        logging.error("Faltan columnas requeridas: %s", sorted(faltantes))
        return None

    gastos["fecha"] = pd.to_datetime(gastos["fecha"], errors="coerce")
    gastos["importe"] = pd.to_numeric(gastos["importe"], errors="coerce")
    gastos = gastos.dropna(subset=["fecha", "categoria", "importe"])

    if gastos.empty:
        print("Error: el archivo no tiene gastos válidos.")
        logging.error("El CSV no contiene filas válidas")
        return None

    logging.info("Se cargaron %s gastos", len(gastos))
    return gastos


def calcular_resumen(gastos):
    """Devuelve la cantidad, el total y las categorías de los gastos."""
    return {
        "cantidad_gastos": int(len(gastos)),
        "total_gastado": round(float(gastos["importe"].sum()), 2),
        "categorias": sorted(gastos["categoria"].dropna().unique().tolist()),
    }


def calcular_estadisticas(gastos):
    """Calcula total, promedio y cantidad para cada categoría."""
    grupos = gastos.groupby("categoria")["importe"]
    tabla = grupos.agg(["sum", "mean", "count"])
    return {
        categoria: {
            "total": round(float(fila["sum"]), 2),
            "promedio": round(float(fila["mean"]), 2),
            "cantidad": int(fila["count"]),
        }
        for categoria, fila in tabla.iterrows()
    }


def filtrar_gastos(gastos, categoria=None, mes=None):
    """Filtra el DataFrame por una categoría, un mes o ambos."""
    resultado = gastos

    if categoria:
        resultado = resultado[
            resultado["categoria"].str.casefold() == categoria.casefold()
        ]

    if mes is not None:
        if not 1 <= mes <= 12:
            raise ValueError("El mes debe estar entre 1 y 12.")
        resultado = resultado[resultado["fecha"].dt.month == mes]

    logging.info(
        "Filtro aplicado: categoría=%s, mes=%s, filas=%s",
        categoria,
        mes,
        len(resultado),
    )
    return resultado


def guardar_resumen(gastos, ruta):
    """Guarda en JSON un resumen general y estadísticas por categoría."""
    if gastos is None:
        resumen = {"cantidad_gastos": 0, "total_gastado": 0.0, "categorias": []}
        estadisticas = {}
    else:
        resumen = calcular_resumen(gastos)
        estadisticas = calcular_estadisticas(gastos)

    contenido = {
        "dataset": "gastos.csv",
        "resumen": resumen,
        "estadisticas_por_categoria": estadisticas,
    }
    ruta = Path(ruta)
    ruta.write_text(
        json.dumps(contenido, ensure_ascii=False, indent=4),
        encoding="utf-8",
    )
    logging.info("Se guardó el resumen en %s", ruta)
    return ruta
