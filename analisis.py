"""Funciones para cargar, validar y analizar los gastos."""

import json
import logging
from pathlib import Path

import pandas as pd

COLUMNAS_REQUERIDAS = {
    "id",
    "fecha",
    "categoria",
    "descripcion",
    "importe",
    "medio_pago",
}


def cargar_gastos(ruta):
    """Lee el CSV, valida sus columnas y convierte los tipos de datos.

    Args:
        ruta: Ubicación del archivo CSV.

    Returns:
        Un DataFrame limpio con los gastos.

    Raises:
        FileNotFoundError: Si no existe el archivo.
        ValueError: Si el CSV no es válido o no contiene gastos válidos.
    """
    try:
        gastos = pd.read_csv(ruta)
    except FileNotFoundError:
        logging.exception("No se encontró el archivo: %s", ruta)
        raise
    except (
        pd.errors.ParserError,
        UnicodeDecodeError,
    ) as error:
        logging.exception("No se pudo leer el CSV: %s", ruta)
        mensaje = "El archivo CSV tiene un formato inválido."
        raise ValueError(mensaje) from error

    faltantes = COLUMNAS_REQUERIDAS - set(gastos.columns)
    if faltantes:
        columnas = ", ".join(sorted(faltantes))
        logging.error("Faltan columnas requeridas: %s", columnas)
        raise ValueError(f"Faltan columnas requeridas: {columnas}.")

    gastos["fecha"] = pd.to_datetime(gastos["fecha"], errors="coerce")
    gastos["importe"] = pd.to_numeric(gastos["importe"], errors="coerce")
    gastos = gastos.dropna(subset=["fecha", "categoria", "importe"])

    if gastos.empty:
        logging.error("El CSV no contiene filas válidas")
        raise ValueError("El archivo no contiene gastos válidos.")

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
    """Calcula el total, el promedio y la cantidad por categoría."""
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
    """Filtra los registros por categoría, mes o ambos criterios."""
    resultado = gastos

    if categoria:
        coincide = (
            resultado["categoria"].str.casefold()
            == categoria.casefold()
        )
        resultado = resultado[coincide]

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
    """Guarda el resumen y las estadísticas en un archivo JSON."""
    if gastos is None:
        resumen = {
            "cantidad_gastos": 0,
            "total_gastado": 0.0,
            "categorias": [],
        }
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
