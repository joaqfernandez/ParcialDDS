"""
Archivo integrador generado automaticamente
Directorio: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion
Fecha: 2025-10-28 22:33:55
Total de archivos integrados: 2
"""

# ================================================================================
# ARCHIVO 1/2: __init__.py
# Ruta: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/__init__.py
# ================================================================================

"""
Sistema de Gestion Forestal - PythonForestal.

Sistema integral de gestion forestal y agricola que demuestra la implementacion
de multiples patrones de diseno de software con enfoque educativo y profesional.

Version: 1.0.0
Fecha: Octubre 2025
"""

__version__ = "1.0.0"
__author__ = "Sistema de Gestion Forestal"

# ================================================================================
# ARCHIVO 2/2: constantes.py
# Ruta: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/constantes.py
# ================================================================================

"""
Constantes del Sistema de Gestion Forestal.

Este modulo centraliza todas las constantes del sistema para evitar magic numbers
y facilitar el mantenimiento. Todas las constantes usan UPPER_SNAKE_CASE segun PEP 8.
"""

# =============================================================================
# CONSTANTES DE AGUA
# =============================================================================

AGUA_MINIMA = 10
"""Cantidad minima de agua en litros para permitir operaciones de riego."""

AGUA_INICIAL_PLANTACION = 500
"""Agua inicial en litros al crear una plantacion."""

AGUA_INICIAL_PINO = 2
"""Agua inicial en litros para un pino recien plantado."""

AGUA_INICIAL_OLIVO = 5
"""Agua inicial en litros para un olivo recien plantado."""

AGUA_INICIAL_LECHUGA = 1
"""Agua inicial en litros para una lechuga recien plantada."""

AGUA_INICIAL_ZANAHORIA = 1
"""Agua inicial en litros para una zanahoria recien plantada."""


# =============================================================================
# CONSTANTES DE SUPERFICIE
# =============================================================================

SUPERFICIE_PINO = 2.0
"""Superficie en metros cuadrados requerida por cada pino."""

SUPERFICIE_OLIVO = 3.0
"""Superficie en metros cuadrados requerida por cada olivo."""

SUPERFICIE_LECHUGA = 0.15
"""Superficie en metros cuadrados requerida por cada lechuga."""

SUPERFICIE_ZANAHORIA = 0.1
"""Superficie en metros cuadrados requerida por cada zanahoria."""


# =============================================================================
# CONSTANTES DE CRECIMIENTO (ARBOLES)
# =============================================================================

ALTURA_INICIAL_PINO = 1.0
"""Altura inicial en metros para pinos recien plantados."""

ALTURA_INICIAL_OLIVO = 0.5
"""Altura inicial en metros para olivos recien plantados."""

CRECIMIENTO_PINO_POR_RIEGO = 0.10
"""Incremento de altura en metros para pino por cada riego."""

CRECIMIENTO_OLIVO_POR_RIEGO = 0.01
"""Incremento de altura en metros para olivo por cada riego."""


# =============================================================================
# CONSTANTES DE ABSORCION DE AGUA
# =============================================================================

ABSORCION_SEASONAL_VERANO = 5
"""Litros de agua absorbidos por arboles en temporada de verano."""

ABSORCION_SEASONAL_INVIERNO = 2
"""Litros de agua absorbidos por arboles en temporada de invierno."""

ABSORCION_CONSTANTE_LECHUGA = 1
"""Litros de agua absorbidos por lechuga (constante todo el año)."""

ABSORCION_CONSTANTE_ZANAHORIA = 2
"""Litros de agua absorbidos por zanahoria (constante todo el año)."""


# =============================================================================
# CONSTANTES DE ESTACIONES (MESES)
# =============================================================================

MES_INICIO_VERANO = 12
"""Mes de inicio de la temporada de verano (Diciembre en hemisferio sur)."""

MES_FIN_VERANO = 3
"""Mes de finalizacion de la temporada de verano (Marzo en hemisferio sur)."""


# =============================================================================
# CONSTANTES DE RIEGO AUTOMATIZADO
# =============================================================================

TEMP_MIN_RIEGO = 8
"""Temperatura minima en grados Celsius para activar riego automatico."""

TEMP_MAX_RIEGO = 15
"""Temperatura maxima en grados Celsius para activar riego automatico."""

HUMEDAD_MAX_RIEGO = 50
"""Humedad maxima en porcentaje para activar riego automatico."""

INTERVALO_LECTURA_TEMPERATURA = 2.0
"""Intervalo en segundos entre lecturas del sensor de temperatura."""

INTERVALO_LECTURA_HUMEDAD = 3.0
"""Intervalo en segundos entre lecturas del sensor de humedad."""

INTERVALO_CONTROL_RIEGO = 2.5
"""Intervalo en segundos entre evaluaciones del controlador de riego."""

DURACION_SISTEMA_RIEGO = 15
"""Duracion en segundos del sistema de riego automatizado en demo."""


# =============================================================================
# CONSTANTES DE SENSORES
# =============================================================================

TEMP_MIN_SENSOR = -25
"""Temperatura minima en grados Celsius que puede leer el sensor."""

TEMP_MAX_SENSOR = 50
"""Temperatura maxima en grados Celsius que puede leer el sensor."""

HUMEDAD_MIN_SENSOR = 0
"""Humedad minima en porcentaje que puede leer el sensor."""

HUMEDAD_MAX_SENSOR = 100
"""Humedad maxima en porcentaje que puede leer el sensor."""


# =============================================================================
# CONSTANTES DE PERSISTENCIA
# =============================================================================

DIRECTORIO_DATOS = "data"
"""Directorio donde se almacenan los archivos de datos persistidos."""

EXTENSION_ARCHIVO_DATOS = ".dat"
"""Extension de archivo para datos serializados con Pickle."""


# =============================================================================
# CONSTANTES DE VALIDACION
# =============================================================================

SUPERFICIE_MINIMA = 0.0
"""Superficie minima permitida (exclusiva, debe ser mayor a 0)."""

AGUA_MINIMA_OPERACION = 0
"""Agua minima permitida (puede ser 0, no negativa)."""

