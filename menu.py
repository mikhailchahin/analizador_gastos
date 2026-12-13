"""Menú de consola para interactuar con el analizador de gastos."""

import logging

from analisis import (
    calcular_estadisticas,
    calcular_resumen,
    cargar_gastos,
    filtrar_gastos,
    guardar_resumen,
)
from configuracion import (
    CARPETA_GRAFICOS,
    RUTA_DATASET,
    RUTA_RESUMEN,
)
from graficos import generar_graficos


def mostrar_menu():
    """Muestra las opciones disponibles."""
    print("\n=== ANALIZADOR DE GASTOS ===")
    print("1. Cargar datos")
    print("2. Ver resumen general")
    print("3. Ver estadísticas por categoría")
    print("4. Filtrar gastos por categoría o mes")
    print("5. Generar gráficos")
    print("6. Guardar resumen y salir")


def mostrar_resumen(gastos):
    """Calcula y presenta los datos generales del CSV."""
    resumen = calcular_resumen(gastos)
    print(f"Cantidad de gastos: {resumen['cantidad_gastos']}")
    print(f"Total gastado: $ {resumen['total_gastado']:.2f}")
    categorias = ", ".join(resumen["categorias"])
    print(f"Categorías: {categorias}")


def mostrar_estadisticas(gastos):
    """Presenta el total, promedio y cantidad por categoría."""
    estadisticas = calcular_estadisticas(gastos)
    for categoria, valores in estadisticas.items():
        print(
            f"{categoria}: total $ {valores['total']:.2f} | "
            f"promedio $ {valores['promedio']:.2f} | "
            f"cantidad {valores['cantidad']}"
        )


def solicitar_filtro(gastos):
    """Solicita una categoría o un mes y devuelve el resultado filtrado."""
    print("Filtrar por:")
    print("1. Categoría")
    print("2. Mes")
    tipo_filtro = input("Elegí una opción: ").strip()

    if tipo_filtro == "1":
        categoria = input("Escribe una categoría: ").strip()
        if not categoria:
            print("La categoría no puede quedar vacía.")
            return None, None
        resultado = filtrar_gastos(gastos, categoria=categoria)
        return resultado, f"categoría: {categoria}"

    if tipo_filtro == "2":
        entrada_mes = input("Escribí el número de mes (1-12): ").strip()
        try:
            mes = int(entrada_mes)
        except ValueError:
            print("El mes debe ser un número entre 1 y 12.")
            return None, None
        if not 1 <= mes <= 12:
            print("El mes debe ser un número entre 1 y 12.")
            return None, None
        resultado = filtrar_gastos(gastos, mes=mes)
        return resultado, f"mes: {mes}"

    print("Opción de filtro inválida.")
    return None, None


def ejecutar_menu():
    """Controla el menú y conserva el último filtro aplicado."""
    gastos = None
    gastos_filtrados = None
    filtro_actual = None

    while True:
        mostrar_menu()
        opcion = input("Elegí una opción: ").strip()

        if opcion == "1":
            try:
                gastos = cargar_gastos(RUTA_DATASET)
            except (OSError, ValueError) as error:
                print(f"No se pudieron cargar los datos: {error}")
                logging.error("Falló la carga del CSV: %s", error)
                gastos = None
                gastos_filtrados = None
                filtro_actual = None
            else:
                gastos_filtrados = None
                filtro_actual = None
                print(f"Se cargaron {len(gastos)} gastos.")
        elif opcion in {"2", "3", "4", "5", "6"} and gastos is None:
            print("Primero tenés que cargar los datos con la opción 1.")
            logging.warning(
                "Se eligió la opción %s sin datos cargados",
                opcion,
            )
        elif opcion == "2":
            mostrar_resumen(gastos)
        elif opcion == "3":
            mostrar_estadisticas(gastos)
        elif opcion == "4":
            resultado, filtro = solicitar_filtro(gastos)
            if resultado is not None:
                gastos_filtrados = resultado
                filtro_actual = filtro
                if resultado.empty:
                    print("No se encontraron gastos con ese filtro.")
                else:
                    print(resultado.to_string(index=False))
        elif opcion == "5":
            datos_grafico = (
                gastos_filtrados if gastos_filtrados is not None else gastos
            )
            if datos_grafico.empty:
                print("El filtro actual no tiene gastos para graficar.")
                continue
            if filtro_actual:
                print(f"Generando gráficos para {filtro_actual}.")
            else:
                print("Generando gráficos con todos los gastos.")
            try:
                rutas = generar_graficos(
                    datos_grafico,
                    CARPETA_GRAFICOS,
                    filtro_actual,
                )
            except OSError as error:
                print(f"No se pudieron guardar los gráficos: {error}")
                logging.exception("Falló la generación de gráficos")
            else:
                for ruta in rutas:
                    print(f"Gráfico guardado en: {ruta}")
        elif opcion == "6":
            try:
                ruta = guardar_resumen(gastos, RUTA_RESUMEN)
            except OSError as error:
                print(f"No se pudo guardar el resumen: {error}")
                logging.exception("Falló el guardado del resumen")
            else:
                print(f"Resumen guardado en: {ruta}")
                logging.info("El programa finalizó")
                break
        else:
            print("Opción inválida. Elegí un número del 1 al 6.")
            logging.warning("Opción inválida: %s", opcion)
