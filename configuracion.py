"""Rutas y configuración general del proyecto."""

import logging
from pathlib import Path

CARPETA_PROYECTO = Path(__file__).resolve().parent
RUTA_DATASET = CARPETA_PROYECTO / "data" / "gastos.csv"
CARPETA_GRAFICOS = CARPETA_PROYECTO / "graficos"
RUTA_RESUMEN = CARPETA_PROYECTO / "resumen.json"
RUTA_LOG = CARPETA_PROYECTO / "analisis.log"


def configurar_logging():
    """Configura el registro de acciones del programa."""
    logging.basicConfig(
        filename=RUTA_LOG,
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s",
        encoding="utf-8",
    )
