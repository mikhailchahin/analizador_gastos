"""Punto de entrada del analizador de gastos."""

import logging

from configuracion import configurar_logging
from menu import ejecutar_menu


def main():
    """Configura el programa y ejecuta el menú principal."""
    configurar_logging()
    try:
        ejecutar_menu()
    except KeyboardInterrupt:
        print("\nEjecución interrumpida por el usuario.")
        logging.info("El usuario interrumpió la ejecución")


if __name__ == "__main__":
    main()
