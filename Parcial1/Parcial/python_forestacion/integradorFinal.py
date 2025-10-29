"""
INTEGRADOR FINAL - CONSOLIDACION COMPLETA DEL PROYECTO
============================================================================
Directorio raiz: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion
Fecha de generacion: 2025-10-28 22:33:55
Total de archivos integrados: 60
Total de directorios procesados: 18
============================================================================
"""

# ==============================================================================
# TABLA DE CONTENIDOS
# ==============================================================================

# DIRECTORIO: .
#   1. __init__.py
#   2. constantes.py
#
# DIRECTORIO: entidades
#   3. __init__.py
#
# DIRECTORIO: entidades/cultivos
#   4. __init__.py
#   5. arbol.py
#   6. cultivo.py
#   7. hortaliza.py
#   8. lechuga.py
#   9. olivo.py
#   10. pino.py
#   11. tipo_aceituna.py
#   12. zanahoria.py
#
# DIRECTORIO: entidades/personal
#   13. __init__.py
#   14. apto_medico.py
#   15. herramienta.py
#   16. tarea.py
#   17. trabajador.py
#
# DIRECTORIO: entidades/terrenos
#   18. __init__.py
#   19. plantacion.py
#   20. registro_forestal.py
#   21. tierra.py
#
# DIRECTORIO: excepciones
#   22. __init__.py
#   23. agua_agotada_exception.py
#   24. forestacion_exception.py
#   25. persistencia_exception.py
#   26. superficie_insuficiente_exception.py
#
# DIRECTORIO: patrones
#   27. __init__.py
#
# DIRECTORIO: patrones/factory
#   28. __init__.py
#   29. cultivo_factory.py
#
# DIRECTORIO: patrones/observer
#   30. __init__.py
#   31. observable.py
#   32. observer.py
#
# DIRECTORIO: patrones/singleton
#   33. __init__.py
#
# DIRECTORIO: patrones/strategy
#   34. __init__.py
#   35. absorcion_agua_strategy.py
#
# DIRECTORIO: patrones/strategy/impl
#   36. __init__.py
#   37. absorcion_constante_strategy.py
#   38. absorcion_seasonal_strategy.py
#
# DIRECTORIO: riego
#   39. __init__.py
#   40. control_riego_task.py
#   41. humedad_reader_task.py
#   42. temperatura_reader_task.py
#
# DIRECTORIO: servicios
#   43. __init__.py
#
# DIRECTORIO: servicios/cultivos
#   44. __init__.py
#   45. arbol_service.py
#   46. cultivo_service.py
#   47. cultivo_service_registry.py
#   48. lechuga_service.py
#   49. olivo_service.py
#   50. pino_service.py
#   51. zanahoria_service.py
#
# DIRECTORIO: servicios/negocio
#   52. __init__.py
#   53. fincas_service.py
#   54. paquete.py
#
# DIRECTORIO: servicios/personal
#   55. __init__.py
#   56. trabajador_service.py
#
# DIRECTORIO: servicios/terrenos
#   57. __init__.py
#   58. plantacion_service.py
#   59. registro_forestal_service.py
#   60. tierra_service.py
#



################################################################################
# DIRECTORIO: .
################################################################################

# ==============================================================================
# ARCHIVO 1/60: __init__.py
# Directorio: .
# Ruta completa: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/__init__.py
# ==============================================================================

"""
Sistema de Gestion Forestal - PythonForestal.

Sistema integral de gestion forestal y agricola que demuestra la implementacion
de multiples patrones de diseno de software con enfoque educativo y profesional.

Version: 1.0.0
Fecha: Octubre 2025
"""

__version__ = "1.0.0"
__author__ = "Sistema de Gestion Forestal"

# ==============================================================================
# ARCHIVO 2/60: constantes.py
# Directorio: .
# Ruta completa: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/constantes.py
# ==============================================================================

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


################################################################################
# DIRECTORIO: entidades
################################################################################

# ==============================================================================
# ARCHIVO 3/60: __init__.py
# Directorio: entidades
# Ruta completa: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/entidades/__init__.py
# ==============================================================================

"""Paquete de entidades del sistema."""

# Cultivos
from python_forestacion.entidades.cultivos.cultivo import Cultivo
from python_forestacion.entidades.cultivos.arbol import Arbol
from python_forestacion.entidades.cultivos.hortaliza import Hortaliza
from python_forestacion.entidades.cultivos.pino import Pino
from python_forestacion.entidades.cultivos.olivo import Olivo
from python_forestacion.entidades.cultivos.tipo_aceituna import TipoAceituna
from python_forestacion.entidades.cultivos.lechuga import Lechuga
from python_forestacion.entidades.cultivos.zanahoria import Zanahoria

# Terrenos
from python_forestacion.entidades.terrenos.tierra import Tierra
from python_forestacion.entidades.terrenos.plantacion import Plantacion
from python_forestacion.entidades.terrenos.registro_forestal import RegistroForestal

# Personal
from python_forestacion.entidades.personal.trabajador import Trabajador
from python_forestacion.entidades.personal.apto_medico import AptoMedico
from python_forestacion.entidades.personal.tarea import Tarea
from python_forestacion.entidades.personal.herramienta import Herramienta

__all__ = [
    # Cultivos
    "Cultivo",
    "Arbol",
    "Hortaliza",
    "Pino",
    "Olivo",
    "TipoAceituna",
    "Lechuga",
    "Zanahoria",
    # Terrenos
    "Tierra",
    "Plantacion",
    "RegistroForestal",
    # Personal
    "Trabajador",
    "AptoMedico",
    "Tarea",
    "Herramienta",
]


################################################################################
# DIRECTORIO: entidades/cultivos
################################################################################

# ==============================================================================
# ARCHIVO 4/60: __init__.py
# Directorio: entidades/cultivos
# Ruta completa: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/entidades/cultivos/__init__.py
# ==============================================================================

"""Paquete de entidades de cultivos."""

from python_forestacion.entidades.cultivos.cultivo import Cultivo
from python_forestacion.entidades.cultivos.arbol import Arbol
from python_forestacion.entidades.cultivos.hortaliza import Hortaliza
from python_forestacion.entidades.cultivos.pino import Pino
from python_forestacion.entidades.cultivos.olivo import Olivo
from python_forestacion.entidades.cultivos.tipo_aceituna import TipoAceituna
from python_forestacion.entidades.cultivos.lechuga import Lechuga
from python_forestacion.entidades.cultivos.zanahoria import Zanahoria

__all__ = [
    "Cultivo",
    "Arbol",
    "Hortaliza",
    "Pino",
    "Olivo",
    "TipoAceituna",
    "Lechuga",
    "Zanahoria",
]

# ==============================================================================
# ARCHIVO 5/60: arbol.py
# Directorio: entidades/cultivos
# Ruta completa: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/entidades/cultivos/arbol.py
# ==============================================================================

"""
Clase base para cultivos de tipo arbol.

Los arboles tienen caracteristicas especificas como altura y crecimiento
a lo largo del tiempo.
"""

from python_forestacion.entidades.cultivos.cultivo import Cultivo


class Arbol(Cultivo):
    """
    Clase base para arboles (Pino, Olivo).

    Los arboles se caracterizan por tener altura y capacidad de crecimiento.

    Attributes:
        _altura: Altura del arbol en metros.
    """

    def __init__(self, agua: int, superficie: float, altura: float):
        """
        Inicializa un arbol con agua, superficie y altura.

        Args:
            agua: Litros de agua iniciales.
            superficie: Metros cuadrados que ocupa.
            altura: Altura inicial en metros.

        Raises:
            ValueError: Si altura es negativa o cero.
        """
        super().__init__(agua, superficie)
        if altura <= 0:
            raise ValueError("La altura debe ser mayor a 0")
        self._altura = altura

    def get_altura(self) -> float:
        """
        Obtiene la altura del arbol.

        Returns:
            Altura en metros.
        """
        return self._altura

    def set_altura(self, altura: float) -> None:
        """
        Establece la altura del arbol.

        Args:
            altura: Nueva altura en metros.

        Raises:
            ValueError: Si altura es negativa o cero.
        """
        if altura <= 0:
            raise ValueError("La altura debe ser mayor a 0")
        self._altura = altura

# ==============================================================================
# ARCHIVO 6/60: cultivo.py
# Directorio: entidades/cultivos
# Ruta completa: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/entidades/cultivos/cultivo.py
# ==============================================================================

"""
Clase base abstracta para todos los cultivos del sistema.

Define la estructura comun que comparten todos los tipos de cultivos
(arboles y hortalizas).
"""

from abc import ABC


class Cultivo(ABC):
    """
    Clase base abstracta para cultivos.

    Esta clase define los atributos comunes a todos los cultivos del sistema,
    incluyendo arboles (Pino, Olivo) y hortalizas (Lechuga, Zanahoria).

    Attributes:
        _agua: Cantidad de agua en litros disponible en el cultivo.
        _superficie: Superficie en metros cuadrados que ocupa el cultivo.
    """

    def __init__(self, agua: int, superficie: float):
        """
        Inicializa un cultivo con agua y superficie.

        Args:
            agua: Litros de agua iniciales del cultivo.
            superficie: Metros cuadrados que ocupa el cultivo.

        Raises:
            ValueError: Si superficie es menor o igual a 0.
            ValueError: Si agua es negativa.
        """
        if superficie <= 0:
            raise ValueError("La superficie debe ser mayor a 0")
        if agua < 0:
            raise ValueError("El agua no puede ser negativa")

        self._agua = agua
        self._superficie = superficie

    def get_agua(self) -> int:
        """
        Obtiene la cantidad de agua del cultivo.

        Returns:
            Litros de agua disponibles.
        """
        return self._agua

    def set_agua(self, agua: int) -> None:
        """
        Establece la cantidad de agua del cultivo.

        Args:
            agua: Nueva cantidad de agua en litros.

        Raises:
            ValueError: Si agua es negativa.
        """
        if agua < 0:
            raise ValueError("El agua no puede ser negativa")
        self._agua = agua

    def get_superficie(self) -> float:
        """
        Obtiene la superficie que ocupa el cultivo.

        Returns:
            Superficie en metros cuadrados.
        """
        return self._superficie

    def set_superficie(self, superficie: float) -> None:
        """
        Establece la superficie del cultivo.

        Args:
            superficie: Nueva superficie en metros cuadrados.

        Raises:
            ValueError: Si superficie es menor o igual a 0.
        """
        if superficie <= 0:
            raise ValueError("La superficie debe ser mayor a 0")
        self._superficie = superficie

# ==============================================================================
# ARCHIVO 7/60: hortaliza.py
# Directorio: entidades/cultivos
# Ruta completa: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/entidades/cultivos/hortaliza.py
# ==============================================================================

"""
Clase base para cultivos de tipo hortaliza.

Las hortalizas son cultivos de ciclo corto que pueden cultivarse en invernadero.
"""

from python_forestacion.entidades.cultivos.cultivo import Cultivo


class Hortaliza(Cultivo):
    """
    Clase base para hortalizas (Lechuga, Zanahoria).

    Las hortalizas se caracterizan por ser cultivos de ciclo corto y
    pueden requerir condiciones de invernadero.

    Attributes:
        _invernadero: Indica si la hortaliza esta en invernadero.
    """

    def __init__(self, agua: int, superficie: float, invernadero: bool):
        """
        Inicializa una hortaliza con agua, superficie e invernadero.

        Args:
            agua: Litros de agua iniciales.
            superficie: Metros cuadrados que ocupa.
            invernadero: True si esta en invernadero, False en caso contrario.
        """
        super().__init__(agua, superficie)
        self._invernadero = invernadero

    def get_invernadero(self) -> bool:
        """
        Obtiene si la hortaliza esta en invernadero.

        Returns:
            True si esta en invernadero, False en caso contrario.
        """
        return self._invernadero

    def set_invernadero(self, invernadero: bool) -> None:
        """
        Establece si la hortaliza esta en invernadero.

        Args:
            invernadero: True para invernadero, False para exterior.
        """
        self._invernadero = invernadero

# ==============================================================================
# ARCHIVO 8/60: lechuga.py
# Directorio: entidades/cultivos
# Ruta completa: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/entidades/cultivos/lechuga.py
# ==============================================================================

"""
Entidad Lechuga - Hortaliza de invernadero con variedad.

Segun US-006: Lechuga es una hortaliza con variedad, superficie de 0.15m²,
agua inicial de 1L y cultivada en invernadero.
"""

from python_forestacion.entidades.cultivos.hortaliza import Hortaliza
from python_forestacion.constantes import (
    AGUA_INICIAL_LECHUGA,
    SUPERFICIE_LECHUGA
)


class Lechuga(Hortaliza):
    """
    Entidad que representa un cultivo de Lechuga.

    La lechuga es una hortaliza de ciclo corto cultivada en invernadero.

    Attributes:
        _variedad: Variedad de la lechuga (ej: Criolla, Romana, Iceberg).
    """

    def __init__(self, variedad: str):
        """
        Inicializa una Lechuga con su variedad.

        Args:
            variedad: Nombre de la variedad de lechuga.
        """
        super().__init__(
            agua=AGUA_INICIAL_LECHUGA,
            superficie=SUPERFICIE_LECHUGA,
            invernadero=True
        )
        self._variedad = variedad

    def get_variedad(self) -> str:
        """
        Obtiene la variedad de la lechuga.

        Returns:
            Nombre de la variedad.
        """
        return self._variedad

    def set_variedad(self, variedad: str) -> None:
        """
        Establece la variedad de la lechuga.

        Args:
            variedad: Nueva variedad de lechuga.
        """
        self._variedad = variedad
        

# ==============================================================================
# ARCHIVO 9/60: olivo.py
# Directorio: entidades/cultivos
# Ruta completa: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/entidades/cultivos/olivo.py
# ==============================================================================

"""
Entidad Olivo - Arbol frutal con tipo de aceituna.

Segun US-005: Olivo es un arbol con tipo de aceituna (Arbequina, Picual, Manzanilla),
superficie de 3.0m², agua inicial de 5L y altura inicial de 0.5m.
"""

from python_forestacion.entidades.cultivos.arbol import Arbol
from python_forestacion.entidades.cultivos.tipo_aceituna import TipoAceituna
from python_forestacion.constantes import (
    AGUA_INICIAL_OLIVO,
    SUPERFICIE_OLIVO,
    ALTURA_INICIAL_OLIVO
)


class Olivo(Arbol):
    """
    Entidad que representa un cultivo de Olivo.

    El olivo es un arbol frutal que produce aceitunas de diferentes tipos.

    Attributes:
        _tipo_aceituna: Tipo de aceituna que produce el olivo.
    """

    def __init__(self, tipo_aceituna: TipoAceituna):
        """
        Inicializa un Olivo con su tipo de aceituna.

        Args:
            tipo_aceituna: Tipo de aceituna (enum TipoAceituna).
        """
        super().__init__(
            agua=AGUA_INICIAL_OLIVO,
            superficie=SUPERFICIE_OLIVO,
            altura=ALTURA_INICIAL_OLIVO
        )
        self._tipo_aceituna = tipo_aceituna

    def get_tipo_aceituna(self) -> TipoAceituna:
        """
        Obtiene el tipo de aceituna del olivo.

        Returns:
            Tipo de aceituna (enum).
        """
        return self._tipo_aceituna

    def set_tipo_aceituna(self, tipo_aceituna: TipoAceituna) -> None:
        """
        Establece el tipo de aceituna del olivo.

        Args:
            tipo_aceituna: Nuevo tipo de aceituna.
        """
        self._tipo_aceituna = tipo_aceituna

# ==============================================================================
# ARCHIVO 10/60: pino.py
# Directorio: entidades/cultivos
# Ruta completa: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/entidades/cultivos/pino.py
# ==============================================================================

"""
Entidad Pino - Arbol de madera con variedad configurable.

Segun US-004: Pino es un arbol con variedad (Parana, Elliott, Taeda),
superficie de 2.0m², agua inicial de 2L y altura inicial de 1.0m.
"""

from python_forestacion.entidades.cultivos.arbol import Arbol
from python_forestacion.constantes import (
    AGUA_INICIAL_PINO,
    SUPERFICIE_PINO,
    ALTURA_INICIAL_PINO
)


class Pino(Arbol):
    """
    Entidad que representa un cultivo de Pino.

    El pino es un arbol maderable con diferentes variedades disponibles
    (Parana, Elliott, Taeda, etc.).

    Attributes:
        _variedad: Variedad del pino (ej: Parana, Elliott, Taeda).
    """

    def __init__(self, variedad: str):
        """
        Inicializa un Pino con su variedad.

        Args:
            variedad: Nombre de la variedad del pino.
        """
        super().__init__(
            agua=AGUA_INICIAL_PINO,
            superficie=SUPERFICIE_PINO,
            altura=ALTURA_INICIAL_PINO
        )
        self._variedad = variedad

    def get_variedad(self) -> str:
        """
        Obtiene la variedad del pino.

        Returns:
            Nombre de la variedad.
        """
        return self._variedad

    def set_variedad(self, variedad: str) -> None:
        """
        Establece la variedad del pino.

        Args:
            variedad: Nueva variedad del pino.
        """
        self._variedad = variedad

# ==============================================================================
# ARCHIVO 11/60: tipo_aceituna.py
# Directorio: entidades/cultivos
# Ruta completa: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/entidades/cultivos/tipo_aceituna.py
# ==============================================================================

"""
Enumeracion de tipos de aceituna disponibles para olivos.

Segun US-005: Los tipos disponibles son Arbequina, Picual y Manzanilla.
"""

from enum import Enum


class TipoAceituna(Enum):
    """
    Tipos de aceituna que pueden producir los olivos.

    Attributes:
        ARBEQUINA: Variedad de aceituna Arbequina.
        PICUAL: Variedad de aceituna Picual.
        MANZANILLA: Variedad de aceituna Manzanilla.
    """

    ARBEQUINA = "Arbequina"
    PICUAL = "Picual"
    MANZANILLA = "Manzanilla"

# ==============================================================================
# ARCHIVO 12/60: zanahoria.py
# Directorio: entidades/cultivos
# Ruta completa: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/entidades/cultivos/zanahoria.py
# ==============================================================================

"""
Entidad Zanahoria - Hortaliza con opcion baby carrot.

Segun US-007: Zanahoria es una hortaliza con opcion baby_carrot (boolean),
superficie de 0.1m² y agua inicial de 1L.
"""

from python_forestacion.entidades.cultivos.hortaliza import Hortaliza
from python_forestacion.constantes import (
    AGUA_INICIAL_ZANAHORIA,
    SUPERFICIE_ZANAHORIA
)


class Zanahoria(Hortaliza):
    """
    Entidad que representa un cultivo de Zanahoria.

    La zanahoria es una hortaliza de raiz que puede ser baby carrot.

    Attributes:
        _baby_carrot: Indica si es una zanahoria tipo baby carrot.
    """

    def __init__(self, baby_carrot: bool):
        """
        Inicializa una Zanahoria con su tipo.

        Args:
            baby_carrot: True si es baby carrot, False si es zanahoria normal.
        """
        super().__init__(
            agua=AGUA_INICIAL_ZANAHORIA,
            superficie=SUPERFICIE_ZANAHORIA,
            invernadero=False
        )
        self._baby_carrot = baby_carrot

    def get_baby_carrot(self) -> bool:
        """
        Obtiene si la zanahoria es tipo baby carrot.

        Returns:
            True si es baby carrot, False en caso contrario.
        """
        return self._baby_carrot

    def set_baby_carrot(self, baby_carrot: bool) -> None:
        """
        Establece si la zanahoria es tipo baby carrot.

        Args:
            baby_carrot: True para baby carrot, False para normal.
        """
        self._baby_carrot = baby_carrot


################################################################################
# DIRECTORIO: entidades/personal
################################################################################

# ==============================================================================
# ARCHIVO 13/60: __init__.py
# Directorio: entidades/personal
# Ruta completa: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/entidades/personal/__init__.py
# ==============================================================================

"""Paquete de entidades de personal."""

from python_forestacion.entidades.personal.apto_medico import AptoMedico
from python_forestacion.entidades.personal.herramienta import Herramienta
from python_forestacion.entidades.personal.tarea import Tarea
from python_forestacion.entidades.personal.trabajador import Trabajador

__all__ = [
    "AptoMedico",
    "Herramienta",
    "Tarea",
    "Trabajador",
]

# ==============================================================================
# ARCHIVO 14/60: apto_medico.py
# Directorio: entidades/personal
# Ruta completa: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/entidades/personal/apto_medico.py
# ==============================================================================

"""
Entidad AptoMedico - Certificacion medica requerida para trabajadores.

Segun US-014: AptoMedico tiene fecha de emision y observaciones medicas.
"""

from datetime import date


class AptoMedico:
    """
    Entidad que representa un certificado de aptitud medica.

    El apto medico es obligatorio para que un trabajador pueda realizar
    tareas en la plantacion.

    Attributes:
        _fecha_emision: Fecha en que se emitio el certificado medico.
        _observaciones: Observaciones o restricciones medicas.
    """

    def __init__(self, fecha_emision: date, observaciones: str = ""):
        """
        Inicializa un AptoMedico con fecha y observaciones.

        Args:
            fecha_emision: Fecha de emision del certificado.
            observaciones: Observaciones medicas (opcional).
        """
        self._fecha_emision = fecha_emision
        self._observaciones = observaciones

    def get_fecha_emision(self) -> date:
        """
        Obtiene la fecha de emision del apto medico.

        Returns:
            Fecha de emision.
        """
        return self._fecha_emision

    def set_fecha_emision(self, fecha_emision: date) -> None:
        """
        Establece la fecha de emision del apto medico.

        Args:
            fecha_emision: Nueva fecha de emision.
        """
        self._fecha_emision = fecha_emision

    def get_observaciones(self) -> str:
        """
        Obtiene las observaciones medicas.

        Returns:
            Observaciones del certificado medico.
        """
        return self._observaciones

    def set_observaciones(self, observaciones: str) -> None:
        """
        Establece las observaciones medicas.

        Args:
            observaciones: Nuevas observaciones.
        """
        self._observaciones = observaciones

# ==============================================================================
# ARCHIVO 15/60: herramienta.py
# Directorio: entidades/personal
# Ruta completa: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/entidades/personal/herramienta.py
# ==============================================================================

"""
Entidad Herramienta - Equipamiento certificado para tareas agricolas.

Segun US-016: Herramienta tiene ID, nombre y certificacion de seguridad.
"""


class Herramienta:
    """
    Entidad que representa una herramienta de trabajo.

    Las herramientas tienen identificador unico, nombre y certificacion
    de higiene y seguridad requerida para uso en plantaciones.

    Attributes:
        _id_herramienta: Identificador unico de la herramienta.
        _nombre: Nombre de la herramienta.
        _certificacion_seguridad: Certificacion de higiene y seguridad.
    """

    def __init__(
        self,
        id_herramienta: int,
        nombre: str,
        certificacion_seguridad: str
    ):
        """
        Inicializa una Herramienta con sus datos.

        Args:
            id_herramienta: Identificador unico.
            nombre: Nombre de la herramienta.
            certificacion_seguridad: Certificacion H&S.

        Raises:
            ValueError: Si id_herramienta es negativo.
        """
        if id_herramienta < 0:
            raise ValueError("El ID de herramienta debe ser un numero positivo")

        self._id_herramienta = id_herramienta
        self._nombre = nombre
        self._certificacion_seguridad = certificacion_seguridad

    def get_id_herramienta(self) -> int:
        """
        Obtiene el ID de la herramienta.

        Returns:
            Identificador de la herramienta.
        """
        return self._id_herramienta

    def set_id_herramienta(self, id_herramienta: int) -> None:
        """
        Establece el ID de la herramienta.

        Args:
            id_herramienta: Nuevo ID.

        Raises:
            ValueError: Si id_herramienta es negativo.
        """
        if id_herramienta < 0:
            raise ValueError("El ID de herramienta debe ser un numero positivo")
        self._id_herramienta = id_herramienta

    def get_nombre(self) -> str:
        """
        Obtiene el nombre de la herramienta.

        Returns:
            Nombre de la herramienta.
        """
        return self._nombre

    def set_nombre(self, nombre: str) -> None:
        """
        Establece el nombre de la herramienta.

        Args:
            nombre: Nuevo nombre.
        """
        self._nombre = nombre

    def get_certificacion_seguridad(self) -> str:
        """
        Obtiene la certificacion de seguridad.

        Returns:
            Certificacion de higiene y seguridad.
        """
        return self._certificacion_seguridad

    def set_certificacion_seguridad(self, certificacion: str) -> None:
        """
        Establece la certificacion de seguridad.

        Args:
            certificacion: Nueva certificacion H&S.
        """
        self._certificacion_seguridad = certificacion   

# ==============================================================================
# ARCHIVO 16/60: tarea.py
# Directorio: entidades/personal
# Ruta completa: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/entidades/personal/tarea.py
# ==============================================================================

"""
Entidad Tarea - Representa una tarea asignada a un trabajador.

Segun US-015: Tarea tiene ID, fecha programada, estado, descripcion
y posible herramienta asociada.
"""

from datetime import date
from typing import TYPE_CHECKING, Optional

if TYPE_CHECKING:
    from python_forestacion.entidades.personal.herramienta import Herramienta


class Tarea:
    """
    Entidad que representa una tarea asignada a un trabajador.

    Las tareas tienen fecha programada, estado (pendiente/completada),
    descripcion y opcionalmente una herramienta requerida.

    Attributes:
        _id_tarea: Identificador unico de la tarea.
        _fecha_programada: Fecha en que debe ejecutarse la tarea.
        _estado: Estado de la tarea (pendiente/completada).
        _descripcion: Descripcion de la tarea a realizar.
        _herramienta: Herramienta requerida para la tarea (opcional).
    """

    def __init__(
        self,
        id_tarea: int,
        fecha_programada: date,
        descripcion: str,
        herramienta: Optional['Herramienta'] = None
    ):
        """
        Inicializa una Tarea con sus datos.

        Args:
            id_tarea: Identificador unico de la tarea.
            fecha_programada: Fecha programada para ejecutar la tarea.
            descripcion: Descripcion de la tarea.
            herramienta: Herramienta requerida (opcional).

        Raises:
            ValueError: Si id_tarea es negativo.
        """
        if id_tarea < 0:
            raise ValueError("El ID de tarea debe ser un numero positivo")

        self._id_tarea = id_tarea
        self._fecha_programada = fecha_programada
        self._estado = "pendiente"
        self._descripcion = descripcion
        self._herramienta = herramienta

    def get_id_tarea(self) -> int:
        """
        Obtiene el ID de la tarea.

        Returns:
            Identificador de la tarea.
        """
        return self._id_tarea

    def set_id_tarea(self, id_tarea: int) -> None:
        """
        Establece el ID de la tarea.

        Args:
            id_tarea: Nuevo ID de tarea.

        Raises:
            ValueError: Si id_tarea es negativo.
        """
        if id_tarea < 0:
            raise ValueError("El ID de tarea debe ser un numero positivo")
        self._id_tarea = id_tarea

    def get_fecha_programada(self) -> date:
        """
        Obtiene la fecha programada de la tarea.

        Returns:
            Fecha programada.
        """
        return self._fecha_programada

    def set_fecha_programada(self, fecha_programada: date) -> None:
        """
        Establece la fecha programada de la tarea.

        Args:
            fecha_programada: Nueva fecha programada.
        """
        self._fecha_programada = fecha_programada

    def get_estado(self) -> str:
        """
        Obtiene el estado de la tarea.

        Returns:
            Estado actual (pendiente/completada).
        """
        return self._estado

    def set_estado(self, estado: str) -> None:
        """
        Establece el estado de la tarea.

        Args:
            estado: Nuevo estado (pendiente/completada).
        """
        self._estado = estado

    def get_descripcion(self) -> str:
        """
        Obtiene la descripcion de la tarea.

        Returns:
            Descripcion de la tarea.
        """
        return self._descripcion

    def set_descripcion(self, descripcion: str) -> None:
        """
        Establece la descripcion de la tarea.

        Args:
            descripcion: Nueva descripcion.
        """
        self._descripcion = descripcion

    def get_herramienta(self) -> Optional['Herramienta']:
        """
        Obtiene la herramienta requerida para la tarea.

        Returns:
            Herramienta requerida o None si no requiere.
        """
        return self._herramienta

    def set_herramienta(self, herramienta: Optional['Herramienta']) -> None:
        """
        Establece la herramienta requerida para la tarea.

        Args:
            herramienta: Herramienta a asignar o None.
        """
        self._herramienta = herramienta

    def marcar_completada(self) -> None:
        """
        Marca la tarea como completada.

        Cambia el estado de la tarea a 'completada'.
        """
        self._estado = "completada"

    def esta_pendiente(self) -> bool:
        """
        Verifica si la tarea esta pendiente.

        Returns:
            True si esta pendiente, False si esta completada.
        """
        return self._estado == "pendiente"

# ==============================================================================
# ARCHIVO 17/60: trabajador.py
# Directorio: entidades/personal
# Ruta completa: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/entidades/personal/trabajador.py
# ==============================================================================

"""
Entidad Trabajador - Persona que realiza tareas en la plantacion.

Segun US-014 y US-015: Trabajador tiene DNI, nombre, apto medico (opcional)
y lista de tareas asignadas.
"""

from typing import List, Optional, TYPE_CHECKING

if TYPE_CHECKING:
    from python_forestacion.entidades.personal.apto_medico import AptoMedico
    from python_forestacion.entidades.personal.tarea import Tarea


class Trabajador:
    """
    Entidad que representa un trabajador agricola.

    Los trabajadores tienen DNI, nombre, apto medico (obligatorio para trabajar)
    y una lista de tareas asignadas.

    Attributes:
        _dni: Documento Nacional de Identidad del trabajador.
        _nombre: Nombre completo del trabajador.
        _apto_medico: Certificado de aptitud medica (opcional).
        _tareas: Lista de tareas asignadas al trabajador.
    """

    def __init__(
        self,
        dni: int,
        nombre: str,
        tareas: List['Tarea'] = None,
        apto_medico: Optional['AptoMedico'] = None
    ):
        """
        Inicializa un Trabajador con sus datos.

        Args:
            dni: Documento Nacional de Identidad.
            nombre: Nombre completo del trabajador.
            tareas: Lista inicial de tareas (opcional).
            apto_medico: Certificado medico (opcional).

        Raises:
            ValueError: Si DNI es negativo.
        """
        if dni < 0:
            raise ValueError("El DNI debe ser un numero positivo")

        self._dni = dni
        self._nombre = nombre
        self._apto_medico = apto_medico
        self._tareas: List['Tarea'] = tareas if tareas is not None else []

    def get_dni(self) -> int:
        """
        Obtiene el DNI del trabajador.

        Returns:
            Documento Nacional de Identidad.
        """
        return self._dni

    def set_dni(self, dni: int) -> None:
        """
        Establece el DNI del trabajador.

        Args:
            dni: Nuevo DNI.

        Raises:
            ValueError: Si DNI es negativo.
        """
        if dni < 0:
            raise ValueError("El DNI debe ser un numero positivo")
        self._dni = dni

    def get_nombre(self) -> str:
        """
        Obtiene el nombre del trabajador.

        Returns:
            Nombre completo.
        """
        return self._nombre

    def set_nombre(self, nombre: str) -> None:
        """
        Establece el nombre del trabajador.

        Args:
            nombre: Nuevo nombre.
        """
        self._nombre = nombre

    def get_apto_medico(self) -> Optional['AptoMedico']:
        """
        Obtiene el apto medico del trabajador.

        Returns:
            Certificado medico o None si no tiene.
        """
        return self._apto_medico

    def set_apto_medico(self, apto_medico: Optional['AptoMedico']) -> None:
        """
        Establece el apto medico del trabajador.

        Args:
            apto_medico: Nuevo certificado medico o None.
        """
        self._apto_medico = apto_medico

    def tiene_apto_medico(self) -> bool:
        """
        Verifica si el trabajador tiene apto medico vigente.

        Returns:
            True si tiene apto medico, False en caso contrario.
        """
        return self._apto_medico is not None

    def get_tareas(self) -> List['Tarea']:
        """
        Obtiene la lista de tareas asignadas.

        Returns:
            Lista de tareas del trabajador.
        """
        return self._tareas

    def agregar_tarea(self, tarea: 'Tarea') -> None:
        """
        Agrega una tarea a la lista del trabajador.

        Args:
            tarea: Tarea a asignar.
        """
        self._tareas.append(tarea)

    def tiene_tareas_pendientes(self) -> bool:
        """
        Verifica si el trabajador tiene tareas pendientes.

        Returns:
            True si tiene al menos una tarea pendiente, False en caso contrario.
        """
        return any(tarea.esta_pendiente() for tarea in self._tareas)

    def obtener_tareas_pendientes(self) -> List['Tarea']:
        """
        Obtiene solo las tareas que estan pendientes.

        Returns:
            Lista de tareas pendientes.
        """
        return [tarea for tarea in self._tareas if tarea.esta_pendiente()]

    def obtener_tareas_ordenadas_por_id(self, descendente: bool = True) -> List['Tarea']:
        """
        Obtiene las tareas ordenadas por ID.

        Args:
            descendente: True para orden descendente, False para ascendente.

        Returns:
            Lista de tareas ordenadas por ID.
        """
        return sorted(self._tareas, key=lambda t: t.get_id_tarea(), reverse=descendente)


################################################################################
# DIRECTORIO: entidades/terrenos
################################################################################

# ==============================================================================
# ARCHIVO 18/60: __init__.py
# Directorio: entidades/terrenos
# Ruta completa: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/entidades/terrenos/__init__.py
# ==============================================================================

"""Paquete de entidades de terrenos."""

from python_forestacion.entidades.terrenos.tierra import Tierra
from python_forestacion.entidades.terrenos.plantacion import Plantacion
from python_forestacion.entidades.terrenos.registro_forestal import RegistroForestal

__all__ = [
    "Tierra",
    "Plantacion",
    "RegistroForestal",
]

# ==============================================================================
# ARCHIVO 19/60: plantacion.py
# Directorio: entidades/terrenos
# Ruta completa: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/entidades/terrenos/plantacion.py
# ==============================================================================

"""
Entidad Plantacion - Organiza cultivos y trabajadores en un terreno.

Segun US-002: Plantacion tiene nombre, superficie, agua disponible,
lista de cultivos y lista de trabajadores.
"""

from typing import List, TYPE_CHECKING
from python_forestacion.constantes import AGUA_INICIAL_PLANTACION

if TYPE_CHECKING:
    from python_forestacion.entidades.cultivos.cultivo import Cultivo
    from python_forestacion.entidades.personal.trabajador import Trabajador


class Plantacion:
    """
    Entidad que representa una plantacion dentro de un terreno.

    La plantacion organiza los cultivos y trabajadores, controla la superficie
    ocupada vs disponible y gestiona el agua disponible para riego.

    Attributes:
        _nombre: Nombre identificatorio de la plantacion.
        _superficie: Superficie maxima disponible en metros cuadrados.
        _agua_disponible: Litros de agua disponibles para riego.
        _cultivos: Lista de cultivos plantados.
        _trabajadores: Lista de trabajadores asignados.
        _superficie_ocupada: Superficie actualmente ocupada por cultivos.
    """

    def __init__(
        self,
        nombre: str,
        superficie: float,
        agua: int = AGUA_INICIAL_PLANTACION
    ):
        """
        Inicializa una Plantacion con nombre, superficie y agua inicial.

        Args:
            nombre: Nombre identificatorio de la plantacion.
            superficie: Superficie maxima en metros cuadrados.
            agua: Agua inicial en litros (default: 500L).

        Raises:
            ValueError: Si superficie es menor o igual a 0.
            ValueError: Si agua es negativa.
        """
        if superficie <= 0:
            raise ValueError("La superficie debe ser mayor a cero")
        if agua < 0:
            raise ValueError("El agua no puede ser negativa")

        self._nombre = nombre
        self._superficie = superficie
        self._agua_disponible = agua
        self._cultivos: List['Cultivo'] = []
        self._trabajadores: List['Trabajador'] = []
        self._superficie_ocupada = 0.0

    def get_nombre(self) -> str:
        """
        Obtiene el nombre de la plantacion.

        Returns:
            Nombre de la plantacion.
        """
        return self._nombre

    def set_nombre(self, nombre: str) -> None:
        """
        Establece el nombre de la plantacion.

        Args:
            nombre: Nuevo nombre.
        """
        self._nombre = nombre

    def get_superficie(self) -> float:
        """
        Obtiene la superficie maxima de la plantacion.

        Returns:
            Superficie total en metros cuadrados.
        """
        return self._superficie

    def set_superficie(self, superficie: float) -> None:
        """
        Establece la superficie maxima de la plantacion.

        Args:
            superficie: Nueva superficie en metros cuadrados.

        Raises:
            ValueError: Si superficie es menor o igual a 0.
        """
        if superficie <= 0:
            raise ValueError("La superficie debe ser mayor a cero")
        self._superficie = superficie

    def get_agua_disponible(self) -> int:
        """
        Obtiene el agua disponible para riego.

        Returns:
            Litros de agua disponibles.
        """
        return self._agua_disponible

    def set_agua_disponible(self, agua: int) -> None:
        """
        Establece el agua disponible para riego.

        Args:
            agua: Nueva cantidad de agua en litros.

        Raises:
            ValueError: Si agua es negativa.
        """
        if agua < 0:
            raise ValueError("El agua no puede ser negativa")
        self._agua_disponible = agua

    def get_cultivos(self) -> List['Cultivo']:
        """
        Obtiene la lista de cultivos plantados.

        Returns:
            Lista de cultivos.
        """
        return self._cultivos

    def agregar_cultivo(self, cultivo: 'Cultivo') -> None:
        """
        Agrega un cultivo a la plantacion.

        Args:
            cultivo: Cultivo a agregar.
        """
        self._cultivos.append(cultivo)
        self._superficie_ocupada += cultivo.get_superficie()

    def get_trabajadores(self) -> List['Trabajador']:
        """
        Obtiene la lista de trabajadores asignados.

        Returns:
            Lista de trabajadores.
        """
        return self._trabajadores

    def agregar_trabajador(self, trabajador: 'Trabajador') -> None:
        """
        Agrega un trabajador a la plantacion.

        Args:
            trabajador: Trabajador a asignar.
        """
        if trabajador not in self._trabajadores:
            self._trabajadores.append(trabajador)

    def get_superficie_ocupada(self) -> float:
        """
        Obtiene la superficie actualmente ocupada por cultivos.

        Returns:
            Superficie ocupada en metros cuadrados.
        """
        return self._superficie_ocupada

    def get_superficie_disponible(self) -> float:
        """
        Calcula la superficie disponible para plantar.

        Returns:
            Superficie disponible (total - ocupada) en metros cuadrados.
        """
        return self._superficie - self._superficie_ocupada

    def incrementar_superficie_ocupada(self, cantidad: float) -> None:
        """
        Incrementa la superficie ocupada.

        Args:
            cantidad: Cantidad de superficie a incrementar.
        """
        self._superficie_ocupada += cantidad

    def decrementar_superficie_ocupada(self, cantidad: float) -> None:
        """
        Decrementa la superficie ocupada.

        Args:
            cantidad: Cantidad de superficie a decrementar.
        """
        self._superficie_ocupada -= cantidad
        if self._superficie_ocupada < 0:
            self._superficie_ocupada = 0.0

# ==============================================================================
# ARCHIVO 20/60: registro_forestal.py
# Directorio: entidades/terrenos
# Ruta completa: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/entidades/terrenos/registro_forestal.py
# ==============================================================================

"""
Entidad RegistroForestal - Vincula terreno, plantacion y datos legales.

Segun US-003: RegistroForestal contiene padron, tierra, plantacion,
propietario y avaluo fiscal.
"""

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from python_forestacion.entidades.terrenos.tierra import Tierra
    from python_forestacion.entidades.terrenos.plantacion import Plantacion


class RegistroForestal:
    """
    Entidad que representa un registro forestal oficial completo.

    El registro forestal vincula un terreno con su plantacion, propietario
    y avaluo fiscal para documentacion oficial y auditoria.

    Attributes:
        _id_padron: Numero de padron unico.
        _tierra: Referencia al terreno.
        _plantacion: Referencia a la plantacion.
        _propietario: Nombre del propietario.
        _avaluo: Avaluo fiscal en moneda local.
    """

    def __init__(
        self,
        id_padron: int,
        tierra: 'Tierra',
        plantacion: 'Plantacion',
        propietario: str,
        avaluo: float
    ):
        """
        Inicializa un RegistroForestal con todos sus datos.

        Args:
            id_padron: Numero de padron unico.
            tierra: Terreno asociado.
            plantacion: Plantacion asociada.
            propietario: Nombre del propietario.
            avaluo: Avaluo fiscal (numero decimal positivo).

        Raises:
            ValueError: Si avaluo es negativo.
            ValueError: Si id_padron es negativo.
        """
        if avaluo < 0:
            raise ValueError("El avaluo no puede ser negativo")
        if id_padron < 0:
            raise ValueError("El padron debe ser un numero positivo")

        self._id_padron = id_padron
        self._tierra = tierra
        self._plantacion = plantacion
        self._propietario = propietario
        self._avaluo = avaluo

    def get_id_padron(self) -> int:
        """
        Obtiene el numero de padron.

        Returns:
            Numero de padron.
        """
        return self._id_padron

    def set_id_padron(self, id_padron: int) -> None:
        """
        Establece el numero de padron.

        Args:
            id_padron: Nuevo numero de padron.

        Raises:
            ValueError: Si id_padron es negativo.
        """
        if id_padron < 0:
            raise ValueError("El padron debe ser un numero positivo")
        self._id_padron = id_padron

    def get_tierra(self) -> 'Tierra':
        """
        Obtiene el terreno asociado.

        Returns:
            Terreno del registro.
        """
        return self._tierra

    def set_tierra(self, tierra: 'Tierra') -> None:
        """
        Establece el terreno asociado.

        Args:
            tierra: Nuevo terreno.
        """
        self._tierra = tierra

    def get_plantacion(self) -> 'Plantacion':
        """
        Obtiene la plantacion asociada.

        Returns:
            Plantacion del registro.
        """
        return self._plantacion

    def set_plantacion(self, plantacion: 'Plantacion') -> None:
        """
        Establece la plantacion asociada.

        Args:
            plantacion: Nueva plantacion.
        """
        self._plantacion = plantacion

    def get_propietario(self) -> str:
        """
        Obtiene el nombre del propietario.

        Returns:
            Nombre del propietario.
        """
        return self._propietario

    def set_propietario(self, propietario: str) -> None:
        """
        Establece el nombre del propietario.

        Args:
            propietario: Nuevo nombre del propietario.
        """
        self._propietario = propietario

    def get_avaluo(self) -> float:
        """
        Obtiene el avaluo fiscal.

        Returns:
            Avaluo fiscal.
        """
        return self._avaluo

    def set_avaluo(self, avaluo: float) -> None:
        """
        Establece el avaluo fiscal.

        Args:
            avaluo: Nuevo avaluo fiscal.

        Raises:
            ValueError: Si avaluo es negativo.
        """
        if avaluo < 0:
            raise ValueError("El avaluo no puede ser negativo")
        self._avaluo = avaluo

    def mostrar_registro(self) -> None:
        """
        Muestra el registro forestal completo en consola.

        Imprime todos los datos del registro en formato legible.
        """
        print("\nREGISTRO FORESTAL")
        print("=================")
        print(f"Padron:      {self._id_padron}")
        print(f"Propietario: {self._propietario}")
        print(f"Avaluo:      {self._avaluo}")
        print(f"Domicilio:   {self._tierra.get_domicilio()}")
        print(f"Superficie:  {self._tierra.get_superficie()}m²")
        print(f"Cantidad de cultivos plantados: {len(self._plantacion.get_cultivos())}")

# ==============================================================================
# ARCHIVO 21/60: tierra.py
# Directorio: entidades/terrenos
# Ruta completa: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/entidades/terrenos/tierra.py
# ==============================================================================

"""
Entidad Tierra - Representa un terreno forestal con registro catastral.

Segun US-001: Tierra tiene padron catastral, superficie y domicilio.
"""

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from python_forestacion.entidades.terrenos.plantacion import Plantacion


class Tierra:
    """
    Entidad que representa un terreno forestal registrado.

    La tierra tiene un padron catastral unico, superficie en metros cuadrados
    y domicilio de ubicacion. Puede tener una plantacion asociada.

    Attributes:
        _id_padron_catastral: Numero de padron catastral unico.
        _superficie: Superficie del terreno en metros cuadrados.
        _domicilio: Domicilio de ubicacion del terreno.
        _finca: Plantacion asociada al terreno (opcional).
    """

    def __init__(
        self,
        id_padron_catastral: int,
        superficie: float,
        domicilio: str
    ):
        """
        Inicializa una Tierra con sus datos catastrales.

        Args:
            id_padron_catastral: Numero de padron catastral (entero positivo).
            superficie: Superficie en metros cuadrados (debe ser mayor a 0).
            domicilio: Domicilio de ubicacion del terreno.

        Raises:
            ValueError: Si superficie es menor o igual a 0.
            ValueError: Si id_padron_catastral es negativo.
        """
        if superficie <= 0:
            raise ValueError("La superficie debe ser mayor a cero")
        if id_padron_catastral < 0:
            raise ValueError("El padron catastral debe ser un numero positivo")

        self._id_padron_catastral = id_padron_catastral
        self._superficie = superficie
        self._domicilio = domicilio
        self._finca = None

    def get_id_padron_catastral(self) -> int:
        """
        Obtiene el numero de padron catastral.

        Returns:
            Numero de padron catastral.
        """
        return self._id_padron_catastral

    def set_id_padron_catastral(self, id_padron_catastral: int) -> None:
        """
        Establece el numero de padron catastral.

        Args:
            id_padron_catastral: Nuevo numero de padron.

        Raises:
            ValueError: Si id_padron_catastral es negativo.
        """
        if id_padron_catastral < 0:
            raise ValueError("El padron catastral debe ser un numero positivo")
        self._id_padron_catastral = id_padron_catastral

    def get_superficie(self) -> float:
        """
        Obtiene la superficie del terreno.

        Returns:
            Superficie en metros cuadrados.
        """
        return self._superficie

    def set_superficie(self, superficie: float) -> None:
        """
        Establece la superficie del terreno.

        Args:
            superficie: Nueva superficie en metros cuadrados.

        Raises:
            ValueError: Si superficie es menor o igual a 0.
        """
        if superficie <= 0:
            raise ValueError("La superficie debe ser mayor a cero")
        self._superficie = superficie

    def get_domicilio(self) -> str:
        """
        Obtiene el domicilio del terreno.

        Returns:
            Domicilio de ubicacion.
        """
        return self._domicilio

    def set_domicilio(self, domicilio: str) -> None:
        """
        Establece el domicilio del terreno.

        Args:
            domicilio: Nuevo domicilio.
        """
        self._domicilio = domicilio

    def get_finca(self) -> 'Plantacion':
        """
        Obtiene la plantacion asociada al terreno.

        Returns:
            Plantacion asociada o None si no tiene.
        """
        return self._finca

    def set_finca(self, finca: 'Plantacion') -> None:
        """
        Establece la plantacion asociada al terreno.

        Args:
            finca: Plantacion a asociar.
        """
        self._finca = finca


################################################################################
# DIRECTORIO: excepciones
################################################################################

# ==============================================================================
# ARCHIVO 22/60: __init__.py
# Directorio: excepciones
# Ruta completa: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/excepciones/__init__.py
# ==============================================================================

"""
Paquete de excepciones del sistema de gestion forestal.

Este paquete contiene la jerarquia de excepciones personalizadas del dominio,
con mensajes descriptivos para usuarios finales y personal tecnico.
"""

from python_forestacion.excepciones.forestacion_exception import ForestacionException
from python_forestacion.excepciones.superficie_insuficiente_exception import (
    SuperficieInsuficienteException
)
from python_forestacion.excepciones.agua_agotada_exception import AguaAgotadaException
from python_forestacion.excepciones.persistencia_exception import PersistenciaException

__all__ = [
    "ForestacionException",
    "SuperficieInsuficienteException",
    "AguaAgotadaException",
    "PersistenciaException",
]

# ==============================================================================
# ARCHIVO 23/60: agua_agotada_exception.py
# Directorio: excepciones
# Ruta completa: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/excepciones/agua_agotada_exception.py
# ==============================================================================

"""
Excepcion para casos de agua agotada en plantaciones.

Se lanza cuando se intenta regar cultivos pero no hay suficiente agua
disponible en la plantacion.
"""

from python_forestacion.excepciones.forestacion_exception import ForestacionException


class AguaAgotadaException(ForestacionException):
    """
    Excepcion lanzada cuando no hay suficiente agua para regar.

    Esta excepcion se utiliza cuando se intenta realizar operaciones de riego
    pero la cantidad de agua disponible es insuficiente.

    Attributes:
        _agua_disponible: Cantidad de agua disponible en litros.
        _agua_requerida: Cantidad de agua necesaria en litros.
    """

    def __init__(self, agua_disponible: int, agua_requerida: int = 0):
        """
        Inicializa la excepcion con datos de agua.

        Args:
            agua_disponible: Litros de agua disponibles en plantacion.
            agua_requerida: Litros de agua necesarios para la operacion.
        """
        if agua_requerida > 0:
            user_message = (
                f"Agua insuficiente para regar. "
                f"Se requieren {agua_requerida}L pero solo hay {agua_disponible}L disponibles."
            )
        else:
            user_message = (
                f"El agua de la plantacion esta agotada ({agua_disponible}L). "
                f"No se pueden realizar operaciones de riego."
            )

        technical_message = (
            f"AguaAgotadaException: "
            f"Disponible={agua_disponible}L, "
            f"Requerida={agua_requerida}L"
        )
        super().__init__(user_message, technical_message)
        self._agua_disponible = agua_disponible
        self._agua_requerida = agua_requerida

    def get_agua_disponible(self) -> int:
        """
        Obtiene la cantidad de agua disponible.

        Returns:
            Litros de agua disponibles.
        """
        return self._agua_disponible

    def get_agua_requerida(self) -> int:
        """
        Obtiene la cantidad de agua requerida.

        Returns:
            Litros de agua necesarios.
        """
        return self._agua_requerida

# ==============================================================================
# ARCHIVO 24/60: forestacion_exception.py
# Directorio: excepciones
# Ruta completa: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/excepciones/forestacion_exception.py
# ==============================================================================

"""
Excepcion base del sistema de gestion forestal.

Este modulo define la excepcion base de la cual heredan todas las excepciones
especificas del dominio forestal.
"""


class ForestacionException(Exception):
    """
    Excepcion base para todas las excepciones del sistema de forestacion.

    Esta clase proporciona funcionalidad comun para todas las excepciones del dominio,
    incluyendo mensajes separados para usuarios finales y personal tecnico.

    Attributes:
        _user_message: Mensaje amigable para mostrar al usuario final.
        _technical_message: Mensaje tecnico detallado para logs y debugging.
    """

    def __init__(self, user_message: str, technical_message: str = ""):
        """
        Inicializa la excepcion con mensajes para usuario y tecnico.

        Args:
            user_message: Mensaje amigable para el usuario final.
            technical_message: Mensaje tecnico detallado (opcional).
        """
        super().__init__(user_message)
        self._user_message = user_message
        self._technical_message = technical_message if technical_message else user_message

    def get_user_message(self) -> str:
        """
        Obtiene el mensaje amigable para el usuario.

        Returns:
            Mensaje de error para mostrar al usuario final.
        """
        return self._user_message

    def get_technical_message(self) -> str:
        """
        Obtiene el mensaje tecnico detallado.

        Returns:
            Mensaje tecnico para logs y debugging.
        """
        return self._technical_message

    def get_full_message(self) -> str:
        """
        Obtiene ambos mensajes combinados.

        Returns:
            Mensaje completo con informacion de usuario y tecnica.
        """
        if self._user_message == self._technical_message:
            return self._user_message
        return f"{self._user_message}\nDetalle tecnico: {self._technical_message}"

# ==============================================================================
# ARCHIVO 25/60: persistencia_exception.py
# Directorio: excepciones
# Ruta completa: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/excepciones/persistencia_exception.py
# ==============================================================================

"""
Excepcion para errores de persistencia de datos.

Se lanza cuando ocurren problemas al guardar o cargar datos del sistema
de archivos.
"""

from python_forestacion.excepciones.forestacion_exception import ForestacionException


class PersistenciaException(ForestacionException):
    """
    Excepcion lanzada cuando falla la persistencia de datos.

    Esta excepcion se utiliza para errores relacionados con operaciones
    de entrada/salida de archivos, como serialization con Pickle.

    Attributes:
        _archivo: Ruta del archivo donde ocurrio el error.
        _operacion: Tipo de operacion que fallo (guardar/cargar).
    """

    def __init__(self, archivo: str, operacion: str, detalle: str = ""):
        """
        Inicializa la excepcion con detalles de la operacion fallida.

        Args:
            archivo: Ruta del archivo involucrado.
            operacion: Tipo de operacion (ej: 'guardar', 'cargar').
            detalle: Informacion adicional sobre el error (opcional).
        """
        user_message = (
            f"Error al {operacion} datos en el archivo '{archivo}'. "
            f"Verifique permisos y espacio en disco."
        )
        technical_message = (
            f"PersistenciaException: "
            f"Operacion='{operacion}', Archivo='{archivo}'"
        )
        if detalle:
            technical_message += f", Detalle: {detalle}"

        super().__init__(user_message, technical_message)
        self._archivo = archivo
        self._operacion = operacion

    def get_archivo(self) -> str:
        """
        Obtiene la ruta del archivo donde ocurrio el error.

        Returns:
            Ruta del archivo.
        """
        return self._archivo

    def get_operacion(self) -> str:
        """
        Obtiene el tipo de operacion que fallo.

        Returns:
            Nombre de la operacion (guardar/cargar).
        """
        return self._operacion

# ==============================================================================
# ARCHIVO 26/60: superficie_insuficiente_exception.py
# Directorio: excepciones
# Ruta completa: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/excepciones/superficie_insuficiente_exception.py
# ==============================================================================

"""
Excepcion para casos de superficie insuficiente en plantaciones.

Se lanza cuando se intenta plantar cultivos pero no hay suficiente superficie
disponible en la plantacion.
"""

from python_forestacion.excepciones.forestacion_exception import ForestacionException


class SuperficieInsuficienteException(ForestacionException):
    """
    Excepcion lanzada cuando no hay suficiente superficie para plantar.

    Esta excepcion se utiliza cuando la superficie requerida para plantar
    cultivos excede la superficie disponible en la plantacion.

    Attributes:
        _superficie_requerida: Superficie total necesaria en metros cuadrados.
        _superficie_disponible: Superficie disponible en la plantacion.
    """

    def __init__(
        self,
        superficie_requerida: float,
        superficie_disponible: float
    ):
        """
        Inicializa la excepcion con datos de superficie.

        Args:
            superficie_requerida: Metros cuadrados necesarios para plantar.
            superficie_disponible: Metros cuadrados disponibles en plantacion.
        """
        user_message = (
            f"No hay suficiente superficie disponible para plantar. "
            f"Se requieren {superficie_requerida:.2f}m² pero solo hay "
            f"{superficie_disponible:.2f}m² disponibles."
        )
        technical_message = (
            f"SuperficieInsuficienteException: "
            f"Requerida={superficie_requerida}, "
            f"Disponible={superficie_disponible}, "
            f"Deficit={superficie_requerida - superficie_disponible}"
        )
        super().__init__(user_message, technical_message)
        self._superficie_requerida = superficie_requerida
        self._superficie_disponible = superficie_disponible

    def get_superficie_requerida(self) -> float:
        """
        Obtiene la superficie requerida.

        Returns:
            Superficie necesaria en metros cuadrados.
        """
        return self._superficie_requerida

    def get_superficie_disponible(self) -> float:
        """
        Obtiene la superficie disponible.

        Returns:
            Superficie disponible en metros cuadrados.
        """
        return self._superficie_disponible

    def get_deficit_superficie(self) -> float:
        """
        Calcula el deficit de superficie.

        Returns:
            Diferencia entre superficie requerida y disponible.
        """
        return self._superficie_requerida - self._superficie_disponible


################################################################################
# DIRECTORIO: patrones
################################################################################

# ==============================================================================
# ARCHIVO 27/60: __init__.py
# Directorio: patrones
# Ruta completa: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/patrones/__init__.py
# ==============================================================================

"""Paquete del patron Strategy."""

from python_forestacion.patrones.strategy.absorcion_agua_strategy import (
    AbsorcionAguaStrategy
)
from python_forestacion.patrones.strategy.impl.absorcion_seasonal_strategy import (
    AbsorcionSeasonalStrategy
)
from python_forestacion.patrones.strategy.impl.absorcion_constante_strategy import (
    AbsorcionConstanteStrategy
)

__all__ = [
    "AbsorcionAguaStrategy",
    "AbsorcionSeasonalStrategy",
    "AbsorcionConstanteStrategy",
]


################################################################################
# DIRECTORIO: patrones/factory
################################################################################

# ==============================================================================
# ARCHIVO 28/60: __init__.py
# Directorio: patrones/factory
# Ruta completa: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/patrones/factory/__init__.py
# ==============================================================================

"""Paquete del patron Factory Method."""

from python_forestacion.patrones.factory.cultivo_factory import CultivoFactory

__all__ = [
    "CultivoFactory",
]

# ==============================================================================
# ARCHIVO 29/60: cultivo_factory.py
# Directorio: patrones/factory
# Ruta completa: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/patrones/factory/cultivo_factory.py
# ==============================================================================

"""
Factory Method para creacion de cultivos.

Implementa el patron Factory Method para encapsular la creacion de diferentes
tipos de cultivos sin que el cliente conozca las clases concretas.

Segun US-TECH-002: Factory usa diccionario de factories (NO if/elif),
retorna tipo base Cultivo y valida entrada con excepciones.
"""

from typing import Dict, Callable
from python_forestacion.entidades.cultivos.cultivo import Cultivo


class CultivoFactory:
    """
    Factory Method para crear cultivos de forma dinamica.

    Esta clase encapsula la logica de creacion de cultivos, permitiendo
    agregar nuevos tipos sin modificar el codigo cliente. Usa un diccionario
    de factories para dispatch en tiempo de ejecucion.

    El cliente solo conoce la interfaz Cultivo, no las clases concretas
    (Pino, Olivo, Lechuga, Zanahoria).
    """

    @staticmethod
    def crear_cultivo(especie: str) -> Cultivo:
        """
        Crea un cultivo segun la especie especificada.

        Este metodo factory retorna el tipo base Cultivo, no tipos concretos.
        Usa un diccionario de factories para determinar que tipo crear,
        facilitando la extension sin modificar codigo existente.

        Args:
            especie: Nombre de la especie a crear (Pino, Olivo, Lechuga, Zanahoria).

        Returns:
            Instancia de tipo Cultivo (interfaz base).

        Raises:
            ValueError: Si la especie especificada no esta registrada.

        Examples:
            >>> cultivo = CultivoFactory.crear_cultivo("Pino")
            >>> isinstance(cultivo, Cultivo)
            True
        """
        # Diccionario de factories - NO usar if/elif cascades
        factories: Dict[str, Callable[[], Cultivo]] = {
            "Pino": CultivoFactory._crear_pino,
            "Olivo": CultivoFactory._crear_olivo,
            "Lechuga": CultivoFactory._crear_lechuga,
            "Zanahoria": CultivoFactory._crear_zanahoria
        }

        # Validacion con excepcion especifica
        if especie not in factories:
            especies_validas = ", ".join(factories.keys())
            raise ValueError(
                f"Especie desconocida: '{especie}'. "
                f"Especies validas: {especies_validas}"
            )

        # Retornar tipo base Cultivo (no tipo concreto)
        return factories[especie]()

    @staticmethod
    def _crear_pino() -> Cultivo:
        """
        Crea una instancia de Pino con valores por defecto.

        Import local para evitar dependencias circulares y mejorar
        tiempo de carga inicial.

        Returns:
            Instancia de Pino (como tipo Cultivo).
        """
        from python_forestacion.entidades.cultivos.pino import Pino
        return Pino(variedad="Parana")

    @staticmethod
    def _crear_olivo() -> Cultivo:
        """
        Crea una instancia de Olivo con valores por defecto.

        Import local para evitar dependencias circulares y mejorar
        tiempo de carga inicial.

        Returns:
            Instancia de Olivo (como tipo Cultivo).
        """
        from python_forestacion.entidades.cultivos.olivo import Olivo
        from python_forestacion.entidades.cultivos.tipo_aceituna import TipoAceituna
        return Olivo(tipo_aceituna=TipoAceituna.ARBEQUINA)

    @staticmethod
    def _crear_lechuga() -> Cultivo:
        """
        Crea una instancia de Lechuga con valores por defecto.

        Import local para evitar dependencias circulares y mejorar
        tiempo de carga inicial.

        Returns:
            Instancia de Lechuga (como tipo Cultivo).
        """
        from python_forestacion.entidades.cultivos.lechuga import Lechuga
        return Lechuga(variedad="Criolla")

    @staticmethod
    def _crear_zanahoria() -> Cultivo:
        """
        Crea una instancia de Zanahoria con valores por defecto.

        Import local para evitar dependencias circulares y mejorar
        tiempo de carga inicial.

        Returns:
            Instancia de Zanahoria (como tipo Cultivo).
        """
        from python_forestacion.entidades.cultivos.zanahoria import Zanahoria
        return Zanahoria(baby_carrot=False)

    @staticmethod
    def obtener_especies_disponibles() -> list:
        """
        Obtiene la lista de especies disponibles en la factory.

        Returns:
            Lista de nombres de especies que se pueden crear.
        """
        return ["Pino", "Olivo", "Lechuga", "Zanahoria"]


################################################################################
# DIRECTORIO: patrones/observer
################################################################################

# ==============================================================================
# ARCHIVO 30/60: __init__.py
# Directorio: patrones/observer
# Ruta completa: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/patrones/observer/__init__.py
# ==============================================================================

"""Paquete del patron Observer."""

from python_forestacion.patrones.observer.observer import Observer
from python_forestacion.patrones.observer.observable import Observable

__all__ = [
    "Observer",
    "Observable",
]

# ==============================================================================
# ARCHIVO 31/60: observable.py
# Directorio: patrones/observer
# Ruta completa: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/patrones/observer/observable.py
# ==============================================================================

"""
Clase Observable para el patron Observer.

Permite que objetos se suscriban para recibir notificaciones de eventos.

Segun US-TECH-003: Usa Generics (TypeVar) para tipo-seguridad y
thread-safety en notificaciones.
"""

import threading
from typing import TypeVar, Generic, List
from python_forestacion.patrones.observer.observer import Observer

T = TypeVar('T')


class Observable(Generic[T]):
    """
    Clase base para objetos observables genericos.

    Los observables mantienen una lista de observadores y los notifican
    cuando ocurre un evento. El tipo generico T define el tipo de evento.

    Type Parameters:
        T: Tipo de evento que se notifica a los observadores.

    Attributes:
        _observadores: Lista de observadores suscritos.
        _lock: Lock para thread-safety en notificaciones.

    Examples:
        >>> class Sensor(Observable[float]):
        ...     def leer_temperatura(self) -> float:
        ...         temp = 25.5
        ...         self.notificar_observadores(temp)
        ...         return temp
    """

    def __init__(self):
        """
        Inicializa el observable con lista vacia de observadores.
        """
        self._observadores: List[Observer[T]] = []
        self._lock = threading.Lock()

    def agregar_observador(self, observador: Observer[T]) -> None:
        """
        Agrega un observador a la lista de suscritos.

        Thread-safe: Usa lock para evitar condiciones de carrera.

        Args:
            observador: Observador a agregar.
        """
        with self._lock:
            if observador not in self._observadores:
                self._observadores.append(observador)

    def eliminar_observador(self, observador: Observer[T]) -> None:
        """
        Elimina un observador de la lista de suscritos.

        Thread-safe: Usa lock para evitar condiciones de carrera.

        Args:
            observador: Observador a eliminar.
        """
        with self._lock:
            if observador in self._observadores:
                self._observadores.remove(observador)

    def notificar_observadores(self, evento: T) -> None:
        """
        Notifica a todos los observadores suscritos con un evento.

        Thread-safe: Crea una copia de la lista antes de iterar para
        evitar problemas si se modifica durante la iteracion.

        Args:
            evento: Evento a notificar (tipo T).
        """
        # Crear copia para thread-safety
        with self._lock:
            observadores_copia = self._observadores.copy()

        # Notificar sin mantener el lock (permite modificaciones concurrentes)
        for observador in observadores_copia:
            observador.actualizar(evento)

    def obtener_cantidad_observadores(self) -> int:
        """
        Obtiene la cantidad de observadores suscritos.

        Returns:
            Numero de observadores.
        """
        with self._lock:
            return len(self._observadores)

# ==============================================================================
# ARCHIVO 32/60: observer.py
# Directorio: patrones/observer
# Ruta completa: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/patrones/observer/observer.py
# ==============================================================================

"""
Interfaz Observer para el patron Observer.

Define el contrato que deben cumplir todos los observadores que deseen
recibir notificaciones de eventos.

Segun US-TECH-003: Usa Generics (TypeVar) para tipo-seguridad.
"""

from abc import ABC, abstractmethod
from typing import TypeVar, Generic

T = TypeVar('T')


class Observer(Generic[T], ABC):
    """
    Interfaz abstracta para observadores genericos.

    Los observadores reciben notificaciones cuando el estado del observable
    cambia. El tipo generico T define el tipo de evento que se notifica.

    Type Parameters:
        T: Tipo de evento que el observador puede recibir.

    Examples:
        >>> class TemperaturaObserver(Observer[float]):
        ...     def actualizar(self, evento: float) -> None:
        ...         print(f"Nueva temperatura: {evento}°C")
    """

    @abstractmethod
    def actualizar(self, evento: T) -> None:
        """
        Metodo llamado cuando el observable notifica un cambio.

        Args:
            evento: Evento notificado por el observable (tipo T).
        """
        pass


################################################################################
# DIRECTORIO: patrones/singleton
################################################################################

# ==============================================================================
# ARCHIVO 33/60: __init__.py
# Directorio: patrones/singleton
# Ruta completa: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/patrones/singleton/__init__.py
# ==============================================================================

"""Paquete del patron Singleton."""


################################################################################
# DIRECTORIO: patrones/strategy
################################################################################

# ==============================================================================
# ARCHIVO 34/60: __init__.py
# Directorio: patrones/strategy
# Ruta completa: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/patrones/strategy/__init__.py
# ==============================================================================

"""Paquete del patron Strategy."""

from python_forestacion.patrones.strategy.absorcion_agua_strategy import (
    AbsorcionAguaStrategy
)
from python_forestacion.patrones.strategy.impl.absorcion_seasonal_strategy import (
    AbsorcionSeasonalStrategy
)
from python_forestacion.patrones.strategy.impl.absorcion_constante_strategy import (
    AbsorcionConstanteStrategy
)

__all__ = [
    "AbsorcionAguaStrategy",
    "AbsorcionSeasonalStrategy",
    "AbsorcionConstanteStrategy",
]

# ==============================================================================
# ARCHIVO 35/60: absorcion_agua_strategy.py
# Directorio: patrones/strategy
# Ruta completa: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/patrones/strategy/absorcion_agua_strategy.py
# ==============================================================================

"""
Interfaz Strategy para algoritmos de absorcion de agua.

Define el contrato que deben implementar todas las estrategias de absorcion
de agua para cultivos.
"""

from abc import ABC, abstractmethod
from datetime import date
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from python_forestacion.entidades.cultivos.cultivo import Cultivo


class AbsorcionAguaStrategy(ABC):
    """
    Interfaz abstracta para estrategias de absorcion de agua.
    """

    @abstractmethod
    def calcular_absorcion(
        self,
        fecha: date,
        temperatura: float,
        humedad: float,
        cultivo: 'Cultivo'
    ) -> int:
        """
        Calcula la cantidad de agua que absorbe un cultivo.

        Args:
            fecha: Fecha actual para determinar temporada.
            temperatura: Temperatura ambiente en grados Celsius.
            humedad: Humedad ambiente en porcentaje.
            cultivo: Cultivo que absorbe agua.

        Returns:
            Cantidad de agua absorbida en litros.
        """
        pass


################################################################################
# DIRECTORIO: patrones/strategy/impl
################################################################################

# ==============================================================================
# ARCHIVO 36/60: __init__.py
# Directorio: patrones/strategy/impl
# Ruta completa: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/patrones/strategy/impl/__init__.py
# ==============================================================================

"""Paquete de implementaciones de Strategy."""

from python_forestacion.patrones.strategy.impl.absorcion_seasonal_strategy import (
    AbsorcionSeasonalStrategy
)
from python_forestacion.patrones.strategy.impl.absorcion_constante_strategy import (
    AbsorcionConstanteStrategy
)

__all__ = [
    "AbsorcionSeasonalStrategy",
    "AbsorcionConstanteStrategy",
]

# ==============================================================================
# ARCHIVO 37/60: absorcion_constante_strategy.py
# Directorio: patrones/strategy/impl
# Ruta completa: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/patrones/strategy/impl/absorcion_constante_strategy.py
# ==============================================================================

"""
Estrategia de absorcion constante para hortalizas.
"""

from datetime import date
from typing import TYPE_CHECKING

from python_forestacion.patrones.strategy.absorcion_agua_strategy import (
    AbsorcionAguaStrategy
)

if TYPE_CHECKING:
    from python_forestacion.entidades.cultivos.cultivo import Cultivo


class AbsorcionConstanteStrategy(AbsorcionAguaStrategy):
    """
    Estrategia de absorcion de agua con cantidad constante.
    """

    def __init__(self, cantidad_constante: int):
        """
        Inicializa la estrategia con una cantidad fija.
        """
        if cantidad_constante < 0:
            raise ValueError("La cantidad constante no puede ser negativa")
        self._cantidad_constante = cantidad_constante

    def calcular_absorcion(
        self,
        fecha: date,
        temperatura: float,
        humedad: float,
        cultivo: 'Cultivo'
    ) -> int:
        """
        Retorna siempre la cantidad constante configurada.
        """
        return self._cantidad_constante

    def get_cantidad_constante(self) -> int:
        """
        Obtiene la cantidad constante configurada.
        """
        return self._cantidad_constante

# ==============================================================================
# ARCHIVO 38/60: absorcion_seasonal_strategy.py
# Directorio: patrones/strategy/impl
# Ruta completa: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/patrones/strategy/impl/absorcion_seasonal_strategy.py
# ==============================================================================

"""
Estrategia de absorcion seasonal para arboles.
"""

from datetime import date
from typing import TYPE_CHECKING

from python_forestacion.patrones.strategy.absorcion_agua_strategy import (
    AbsorcionAguaStrategy
)
from python_forestacion.constantes import (
    ABSORCION_SEASONAL_VERANO,
    ABSORCION_SEASONAL_INVIERNO,
    MES_INICIO_VERANO,
    MES_FIN_VERANO
)

if TYPE_CHECKING:
    from python_forestacion.entidades.cultivos.cultivo import Cultivo


class AbsorcionSeasonalStrategy(AbsorcionAguaStrategy):
    """
    Estrategia de absorcion de agua basada en temporadas.
    """

    def calcular_absorcion(
        self,
        fecha: date,
        temperatura: float,
        humedad: float,
        cultivo: 'Cultivo'
    ) -> int:
        """
        Calcula absorcion segun la temporada del año.
        """
        mes = fecha.month

        if mes == MES_INICIO_VERANO or mes <= MES_FIN_VERANO:
            return ABSORCION_SEASONAL_VERANO
        else:
            return ABSORCION_SEASONAL_INVIERNO


################################################################################
# DIRECTORIO: riego
################################################################################

# ==============================================================================
# ARCHIVO 39/60: __init__.py
# Directorio: riego
# Ruta completa: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/riego/__init__.py
# ==============================================================================

"""Paquete del sistema de riego automatizado."""

from python_forestacion.riego.temperatura_reader_task import TemperaturaReaderTask
from python_forestacion.riego.humedad_reader_task import HumedadReaderTask
from python_forestacion.riego.control_riego_task import ControlRiegoTask

__all__ = [
    "TemperaturaReaderTask",
    "HumedadReaderTask",
    "ControlRiegoTask",
]

# ==============================================================================
# ARCHIVO 40/60: control_riego_task.py
# Directorio: riego
# Ruta completa: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/riego/control_riego_task.py
# ==============================================================================

"""
Controlador de riego automatizado.

Segun US-012 y US-TECH-003: Controlador es Observer[float] que recibe
notificaciones de sensores y activa riego cuando se cumplen condiciones.
"""

import threading
import time
from datetime import date
from typing import TYPE_CHECKING

from python_forestacion.patrones.observer.observer import Observer
from python_forestacion.constantes import (
    TEMP_MIN_RIEGO,
    TEMP_MAX_RIEGO,
    HUMEDAD_MAX_RIEGO,
    INTERVALO_CONTROL_RIEGO,
    TEMP_MIN_SENSOR,
    TEMP_MAX_SENSOR,
    HUMEDAD_MIN_SENSOR,
    HUMEDAD_MAX_SENSOR
)

if TYPE_CHECKING:
    from python_forestacion.entidades.terrenos.plantacion import Plantacion
    from python_forestacion.servicios.terrenos.plantacion_service import (
        PlantacionService
    )


class ControlRiegoTask(threading.Thread, Observer[float]):
    """
    Controlador de riego automatizado que observa sensores.

    Este controlador es Observer[float] que recibe notificaciones de temperatura
    y humedad. Riega la plantacion cuando se cumplen las condiciones:
    - Temperatura entre TEMP_MIN_RIEGO y TEMP_MAX_RIEGO
    - Humedad menor a HUMEDAD_MAX_RIEGO

    Attributes:
        _plantacion: Plantacion a regar.
        _plantacion_service: Servicio para regar.
        _ultima_temperatura: Ultima temperatura recibida.
        _ultima_humedad: Ultima humedad recibida.
        _detenido: Evento para detener el thread.
        _lock: Lock para thread-safety en lecturas.
    """

    def __init__(
        self,
        sensor_temperatura: 'TemperaturaReaderTask',
        sensor_humedad: 'HumedadReaderTask',
        plantacion: 'Plantacion',
        plantacion_service: 'PlantacionService'
    ):
        """
        Inicializa el controlador y se suscribe a los sensores.

        Args:
            sensor_temperatura: Sensor de temperatura (Observable).
            sensor_humedad: Sensor de humedad (Observable).
            plantacion: Plantacion a regar.
            plantacion_service: Servicio para operaciones de riego.
        """
        threading.Thread.__init__(self)
        Observer.__init__(self)

        self._plantacion = plantacion
        self._plantacion_service = plantacion_service

        self._ultima_temperatura = 0.0
        self._ultima_humedad = 0.0
        self._detenido = threading.Event()
        self._lock = threading.Lock()

        # Suscribirse a sensores (patron Observer)
        sensor_temperatura.agregar_observador(self)
        sensor_humedad.agregar_observador(self)

        self.daemon = True

    def actualizar(self, evento: float) -> None:
        """
        Recibe notificaciones de sensores (patron Observer).

        Este metodo es llamado automaticamente por los sensores cuando
        hay nuevas lecturas. Determina si es temperatura o humedad
        por el contexto del rango de valores.

        Args:
            evento: Valor del sensor (temperatura o humedad).
        """
        with self._lock:
            # Determinar si es temperatura o humedad por rango
            if TEMP_MIN_SENSOR <= evento <= TEMP_MAX_SENSOR:
                self._ultima_temperatura = evento
            elif HUMEDAD_MIN_SENSOR <= evento <= HUMEDAD_MAX_SENSOR:
                self._ultima_humedad = evento

    def run(self) -> None:
        """
        Ejecuta el loop de control de riego.

        Evalua condiciones cada INTERVALO_CONTROL_RIEGO segundos
        y riega si se cumplen.
        """
        print("[CONTROL RIEGO] Iniciado")

        while not self._detenido.is_set():
            # Leer valores actuales thread-safe
            with self._lock:
                temp_actual = self._ultima_temperatura
                hum_actual = self._ultima_humedad

            # Evaluar condiciones de riego
            if self._debe_regar(temp_actual, hum_actual):
                self._ejecutar_riego()

            # Esperar intervalo antes de siguiente evaluacion
            time.sleep(INTERVALO_CONTROL_RIEGO)

        print("[CONTROL RIEGO] Detenido")

    def _debe_regar(self, temperatura: float, humedad: float) -> bool:
        """
        Determina si se deben cumplir las condiciones para regar.

        Condiciones:
        - Temperatura entre TEMP_MIN_RIEGO y TEMP_MAX_RIEGO
        - Humedad menor a HUMEDAD_MAX_RIEGO

        Args:
            temperatura: Temperatura actual en grados Celsius.
            humedad: Humedad actual en porcentaje.

        Returns:
            True si se debe regar, False en caso contrario.
        """
        temp_ok = TEMP_MIN_RIEGO <= temperatura <= TEMP_MAX_RIEGO
        hum_ok = humedad < HUMEDAD_MAX_RIEGO
        return temp_ok and hum_ok

    def _ejecutar_riego(self) -> None:
        """
        Ejecuta el riego de la plantacion.

        Intenta regar la plantacion usando el servicio. Maneja excepciones
        si no hay suficiente agua.
        """
        try:
            # Usar fecha actual y valores de sensores
            self._plantacion_service.regar(
                plantacion=self._plantacion,
                fecha=date.today(),
                temperatura=self._ultima_temperatura,
                humedad=self._ultima_humedad
            )
            print(f"[RIEGO] Ejecutado (T={self._ultima_temperatura:.1f}°C, H={self._ultima_humedad:.1f}%)")

        except Exception as e:
            print(f"[RIEGO] Error: {e}")

    def detener(self) -> None:
        """
        Detiene el thread de forma segura.

        Establece el evento de detencion para salir del loop.
        """
        self._detenido.set()

# ==============================================================================
# ARCHIVO 41/60: humedad_reader_task.py
# Directorio: riego
# Ruta completa: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/riego/humedad_reader_task.py
# ==============================================================================

"""
Tarea de lectura de humedad en thread separado.

Segun US-011 y US-TECH-003: Sensor de humedad es Observable[float]
que notifica lecturas cada 3 segundos.
"""

import threading
import time
import random
from python_forestacion.patrones.observer.observable import Observable
from python_forestacion.constantes import (
    HUMEDAD_MIN_SENSOR,
    HUMEDAD_MAX_SENSOR,
    INTERVALO_LECTURA_HUMEDAD
)


class HumedadReaderTask(threading.Thread, Observable[float]):
    """
    Tarea que lee humedad en un thread separado.

    Este sensor es Observable[float] que notifica humedad a sus observadores.
    Hereda de threading.Thread para ejecucion concurrente y de Observable[float]
    para implementar el patron Observer con tipo-seguridad.

    Attributes:
        _detenido: Evento para detener el thread de forma segura.
    """

    def __init__(self):
        """
        Inicializa el sensor de humedad.

        Inicializa tanto Thread como Observable[float].
        """
        threading.Thread.__init__(self)
        Observable.__init__(self)
        self._detenido = threading.Event()
        self.daemon = True  # Thread daemon para terminacion limpia

    def run(self) -> None:
        """
        Ejecuta el loop de lectura de humedad.

        Lee humedad cada INTERVALO_LECTURA_HUMEDAD segundos
        y notifica a todos los observadores suscritos.
        """
        print("[SENSOR HUM] Iniciado")

        while not self._detenido.is_set():
            # Simular lectura de sensor (humedad aleatoria)
            humedad = random.uniform(HUMEDAD_MIN_SENSOR, HUMEDAD_MAX_SENSOR)

            # Notificar a observadores (patron Observer)
            self.notificar_observadores(humedad)

            # Esperar intervalo antes de siguiente lectura
            time.sleep(INTERVALO_LECTURA_HUMEDAD)

        print("[SENSOR HUM] Detenido")

    def detener(self) -> None:
        """
        Detiene el thread de forma segura.

        Establece el evento de detencion para salir del loop.
        """
        self._detenido.set()

# ==============================================================================
# ARCHIVO 42/60: temperatura_reader_task.py
# Directorio: riego
# Ruta completa: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/riego/temperatura_reader_task.py
# ==============================================================================

"""
Tarea de lectura de temperatura en thread separado.

Segun US-010 y US-TECH-003: Sensor de temperatura es Observable[float]
que notifica lecturas cada 2 segundos.
"""

import threading
import time
import random
from python_forestacion.patrones.observer.observable import Observable
from python_forestacion.constantes import (
    TEMP_MIN_SENSOR,
    TEMP_MAX_SENSOR,
    INTERVALO_LECTURA_TEMPERATURA
)


class TemperaturaReaderTask(threading.Thread, Observable[float]):
    """
    Tarea que lee temperatura en un thread separado.

    Este sensor es Observable[float] que notifica temperatura a sus observadores.
    Hereda de threading.Thread para ejecucion concurrente y de Observable[float]
    para implementar el patron Observer con tipo-seguridad.

    Attributes:
        _detenido: Evento para detener el thread de forma segura.
    """

    def __init__(self):
        """
        Inicializa el sensor de temperatura.

        Inicializa tanto Thread como Observable[float].
        """
        threading.Thread.__init__(self)
        Observable.__init__(self)
        self._detenido = threading.Event()
        self.daemon = True  # Thread daemon para terminacion limpia

    def run(self) -> None:
        """
        Ejecuta el loop de lectura de temperatura.

        Lee temperatura cada INTERVALO_LECTURA_TEMPERATURA segundos
        y notifica a todos los observadores suscritos.
        """
        print("[SENSOR TEMP] Iniciado")

        while not self._detenido.is_set():
            # Simular lectura de sensor (temperatura aleatoria)
            temperatura = random.uniform(TEMP_MIN_SENSOR, TEMP_MAX_SENSOR)

            # Notificar a observadores (patron Observer)
            self.notificar_observadores(temperatura)

            # Esperar intervalo antes de siguiente lectura
            time.sleep(INTERVALO_LECTURA_TEMPERATURA)

        print("[SENSOR TEMP] Detenido")

    def detener(self) -> None:
        """
        Detiene el thread de forma segura.

        Establece el evento de detencion para salir del loop.
        """
        self._detenido.set()


################################################################################
# DIRECTORIO: servicios
################################################################################

# ==============================================================================
# ARCHIVO 43/60: __init__.py
# Directorio: servicios
# Ruta completa: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/servicios/__init__.py
# ==============================================================================

"""Paquete de servicios de negocio."""

# Servicios de Cultivos
from python_forestacion.servicios.cultivos.cultivo_service import CultivoService
from python_forestacion.servicios.cultivos.arbol_service import ArbolService
from python_forestacion.servicios.cultivos.pino_service import PinoService
from python_forestacion.servicios.cultivos.olivo_service import OlivoService
from python_forestacion.servicios.cultivos.lechuga_service import LechugaService
from python_forestacion.servicios.cultivos.zanahoria_service import ZanahoriaService

# Servicios de Terrenos
from python_forestacion.servicios.terrenos.tierra_service import TierraService
from python_forestacion.servicios.terrenos.plantacion_service import PlantacionService
from python_forestacion.servicios.terrenos.registro_forestal_service import (
    RegistroForestalService
)

# Servicios de Personal
from python_forestacion.servicios.personal.trabajador_service import TrabajadorService

__all__ = [
    # Cultivos
    "CultivoService",
    "ArbolService",
    "PinoService",
    "OlivoService",
    "LechugaService",
    "ZanahoriaService",
    # Terrenos
    "TierraService",
    "PlantacionService",
    "RegistroForestalService",
    # Personal
    "TrabajadorService",
]


################################################################################
# DIRECTORIO: servicios/cultivos
################################################################################

# ==============================================================================
# ARCHIVO 44/60: __init__.py
# Directorio: servicios/cultivos
# Ruta completa: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/servicios/cultivos/__init__.py
# ==============================================================================

"""Paquete de servicios de cultivos."""

from python_forestacion.servicios.cultivos.cultivo_service import CultivoService
from python_forestacion.servicios.cultivos.arbol_service import ArbolService
from python_forestacion.servicios.cultivos.pino_service import PinoService
from python_forestacion.servicios.cultivos.olivo_service import OlivoService
from python_forestacion.servicios.cultivos.lechuga_service import LechugaService
from python_forestacion.servicios.cultivos.zanahoria_service import ZanahoriaService
from python_forestacion.servicios.cultivos.cultivo_service_registry import (
    CultivoServiceRegistry
)

__all__ = [
    "CultivoService",
    "ArbolService",
    "PinoService",
    "OlivoService",
    "LechugaService",
    "ZanahoriaService",
    "CultivoServiceRegistry",
]

# ==============================================================================
# ARCHIVO 45/60: arbol_service.py
# Directorio: servicios/cultivos
# Ruta completa: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/servicios/cultivos/arbol_service.py
# ==============================================================================

"""
Servicio base para operaciones con arboles.

Extiende CultivoService agregando funcionalidad especifica para arboles,
como crecimiento en altura.
"""

from typing import TYPE_CHECKING
from python_forestacion.servicios.cultivos.cultivo_service import CultivoService

if TYPE_CHECKING:
    from python_forestacion.entidades.cultivos.arbol import Arbol
    from python_forestacion.patrones.strategy.absorcion_agua_strategy import (
        AbsorcionAguaStrategy
    )


class ArbolService(CultivoService):
    """
    Servicio base para operaciones con arboles.

    Los arboles tienen altura y pueden crecer. Este servicio proporciona
    funcionalidad comun a todos los arboles (Pino, Olivo).

    Attributes:
        _crecimiento_por_riego: Incremento de altura en metros por riego.
    """

    def __init__(
        self,
        estrategia_absorcion: 'AbsorcionAguaStrategy',
        crecimiento_por_riego: float
    ):
        """
        Inicializa el servicio de arbol con estrategia y crecimiento.

        Args:
            estrategia_absorcion: Estrategia de absorcion de agua.
            crecimiento_por_riego: Incremento de altura en metros por riego.
        """
        super().__init__(estrategia_absorcion)
        self._crecimiento_por_riego = crecimiento_por_riego

    def crecer(self, arbol: 'Arbol') -> None:
        """
        Aumenta la altura del arbol.

        Args:
            arbol: Arbol que crece.
        """
        altura_actual = arbol.get_altura()
        arbol.set_altura(altura_actual + self._crecimiento_por_riego)

    def mostrar_datos(self, arbol: 'Arbol') -> None:
        """
        Muestra los datos del arbol en consola.

        Args:
            arbol: Arbol a mostrar.
        """
        super().mostrar_datos(arbol)
        print(f"  Altura: {arbol.get_altura():.2f}m")

# ==============================================================================
# ARCHIVO 46/60: cultivo_service.py
# Directorio: servicios/cultivos
# Ruta completa: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/servicios/cultivos/cultivo_service.py
# ==============================================================================

"""
Servicio base para operaciones con cultivos.

Define la logica comun a todos los servicios de cultivos, incluyendo
absorcion de agua usando el patron Strategy.

Segun US-TECH-004: Los servicios reciben la estrategia de absorcion
via constructor (inyeccion de dependencias) y delegan el calculo.
"""

from abc import ABC
from datetime import date
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from python_forestacion.entidades.cultivos.cultivo import Cultivo
    from python_forestacion.patrones.strategy.absorcion_agua_strategy import (
        AbsorcionAguaStrategy
    )


class CultivoService(ABC):
    """
    Servicio base abstracto para operaciones con cultivos.

    Esta clase proporciona funcionalidad comun a todos los servicios de cultivos,
    incluyendo absorcion de agua mediante el patron Strategy. Las subclases
    pueden personalizar el comportamiento mediante herencia.

    Attributes:
        _estrategia_absorcion: Estrategia de absorcion de agua inyectada.
    """

    def __init__(self, estrategia_absorcion: 'AbsorcionAguaStrategy'):
        """
        Inicializa el servicio con una estrategia de absorcion.

        Args:
            estrategia_absorcion: Estrategia para calcular absorcion de agua.
        """
        self._estrategia_absorcion = estrategia_absorcion

    def absorver_agua(
        self,
        cultivo: 'Cultivo',
        fecha: date,
        temperatura: float,
        humedad: float
    ) -> int:
        """
        Calcula y aplica la absorcion de agua del cultivo.

        Este metodo delega el calculo a la estrategia inyectada (patron Strategy),
        luego actualiza el agua del cultivo con la cantidad absorbida.

        Args:
            cultivo: Cultivo que absorbe agua.
            fecha: Fecha actual para calculo seasonal.
            temperatura: Temperatura ambiente en grados Celsius.
            humedad: Humedad ambiente en porcentaje.

        Returns:
            Cantidad de agua absorbida en litros.
        """
        # Delegar calculo a la estrategia (patron Strategy)
        agua_absorbida = self._estrategia_absorcion.calcular_absorcion(
            fecha=fecha,
            temperatura=temperatura,
            humedad=humedad,
            cultivo=cultivo
        )

        # Actualizar agua del cultivo
        agua_actual = cultivo.get_agua()
        cultivo.set_agua(agua_actual + agua_absorbida)

        return agua_absorbida

    def mostrar_datos(self, cultivo: 'Cultivo') -> None:
        """
        Muestra los datos basicos del cultivo en consola.

        Las subclases pueden sobrescribir este metodo para agregar
        informacion especifica del tipo de cultivo.

        Args:
            cultivo: Cultivo a mostrar.
        """
        print(f"  Agua: {cultivo.get_agua()}L")
        print(f"  Superficie: {cultivo.get_superficie()}m²")

# ==============================================================================
# ARCHIVO 47/60: cultivo_service_registry.py
# Directorio: servicios/cultivos
# Ruta completa: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/servicios/cultivos/cultivo_service_registry.py
# ==============================================================================

"""
Registry Singleton para dispatch polimorfico de servicios de cultivos.

Segun US-TECH-001 y US-TECH-005: Implementa Singleton thread-safe con
double-checked locking para garantizar una unica instancia compartida.
"""

import threading
from datetime import date
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from python_forestacion.entidades.cultivos.cultivo import Cultivo


class CultivoServiceRegistry:
    """
    Singleton Registry para dispatch polimorfico de servicios de cultivos.
    """

    _instance = None
    _lock = threading.Lock()

    def __new__(cls):
        """
        Controla la creacion de instancia unica (Singleton pattern).
        """
        if cls._instance is None:
            with cls._lock:
                if cls._instance is None:
                    cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self):
        """
        Inicializa el registry con servicios y handlers.
        """
        # Evitar reinicializacion
        if hasattr(self, '_inicializado') and self._inicializado:
            return

        # Imports locales
        from python_forestacion.servicios.cultivos.pino_service import PinoService
        from python_forestacion.servicios.cultivos.olivo_service import OlivoService
        from python_forestacion.servicios.cultivos.lechuga_service import LechugaService
        from python_forestacion.servicios.cultivos.zanahoria_service import (
            ZanahoriaService
        )
        from python_forestacion.entidades.cultivos.pino import Pino
        from python_forestacion.entidades.cultivos.olivo import Olivo
        from python_forestacion.entidades.cultivos.lechuga import Lechuga
        from python_forestacion.entidades.cultivos.zanahoria import Zanahoria

        # Crear servicios
        self._pino_service = PinoService()
        self._olivo_service = OlivoService()
        self._lechuga_service = LechugaService()
        self._zanahoria_service = ZanahoriaService()

        # Diccionario de handlers para absorber_agua
        self._absorber_agua_handlers = {
            Pino: self._absorber_agua_pino,
            Olivo: self._absorber_agua_olivo,
            Lechuga: self._absorber_agua_lechuga,
            Zanahoria: self._absorber_agua_zanahoria
        }

        # Diccionario de handlers para mostrar_datos
        self._mostrar_datos_handlers = {
            Pino: self._mostrar_datos_pino,
            Olivo: self._mostrar_datos_olivo,
            Lechuga: self._mostrar_datos_lechuga,
            Zanahoria: self._mostrar_datos_zanahoria
        }

        # Diccionario de handlers para crecer
        self._crecer_handlers = {
            Pino: self._crecer_pino,
            Olivo: self._crecer_olivo
        }

        self._inicializado = True

    @classmethod
    def get_instance(cls) -> 'CultivoServiceRegistry':
        """
        Obtiene la instancia unica del Singleton.
        """
        if cls._instance is None:
            cls._instance = cls()
        else:
            # Asegurar que esta inicializado
            cls._instance.__init__()
        return cls._instance

    def absorber_agua(
        self,
        cultivo: 'Cultivo',
        fecha: date,
        temperatura: float,
        humedad: float
    ) -> int:
        """
        Delega absorcion de agua al servicio apropiado.
        """
        tipo = type(cultivo)
        if tipo not in self._absorber_agua_handlers:
            raise ValueError(f"Tipo de cultivo no registrado: {tipo.__name__}")

        return self._absorber_agua_handlers[tipo](cultivo, fecha, temperatura, humedad)

    def calcular_absorcion_previa(
        self,
        cultivo: 'Cultivo',
        fecha: date,
        temperatura: float,
        humedad: float
    ) -> int:
        """
        Calcula cuanta agua absorberia un cultivo sin aplicarla.
        """
        tipo = type(cultivo)
        if tipo not in self._absorber_agua_handlers:
            raise ValueError(f"Tipo de cultivo no registrado: {tipo.__name__}")

        servicio = self._obtener_servicio_por_tipo(tipo)
        return servicio._estrategia_absorcion.calcular_absorcion(
            fecha=fecha,
            temperatura=temperatura,
            humedad=humedad,
            cultivo=cultivo
        )

    def mostrar_datos(self, cultivo: 'Cultivo') -> None:
        """
        Delega mostracion de datos al servicio apropiado.
        """
        tipo = type(cultivo)
        if tipo not in self._mostrar_datos_handlers:
            raise ValueError(f"Tipo de cultivo no registrado: {tipo.__name__}")

        self._mostrar_datos_handlers[tipo](cultivo)

    def crecer(self, cultivo: 'Cultivo') -> None:
        """
        Hace crecer un arbol si es aplicable.
        """
        tipo = type(cultivo)
        if tipo not in self._crecer_handlers:
            raise ValueError(f"El tipo {tipo.__name__} no puede crecer (no es arbol)")

        self._crecer_handlers[tipo](cultivo)

    # Handlers dedicados
    def _absorber_agua_pino(self, cultivo, fecha, temperatura, humedad) -> int:
        """Handler para absorcion de agua de Pino."""
        return self._pino_service.absorver_agua(cultivo, fecha, temperatura, humedad)

    def _absorber_agua_olivo(self, cultivo, fecha, temperatura, humedad) -> int:
        """Handler para absorcion de agua de Olivo."""
        return self._olivo_service.absorver_agua(cultivo, fecha, temperatura, humedad)

    def _absorber_agua_lechuga(self, cultivo, fecha, temperatura, humedad) -> int:
        """Handler para absorcion de agua de Lechuga."""
        return self._lechuga_service.absorver_agua(cultivo, fecha, temperatura, humedad)

    def _absorber_agua_zanahoria(self, cultivo, fecha, temperatura, humedad) -> int:
        """Handler para absorcion de agua de Zanahoria."""
        return self._zanahoria_service.absorver_agua(cultivo, fecha, temperatura, humedad)

    def _mostrar_datos_pino(self, cultivo) -> None:
        """Handler para mostracion de datos de Pino."""
        self._pino_service.mostrar_datos(cultivo)

    def _mostrar_datos_olivo(self, cultivo) -> None:
        """Handler para mostracion de datos de Olivo."""
        self._olivo_service.mostrar_datos(cultivo)

    def _mostrar_datos_lechuga(self, cultivo) -> None:
        """Handler para mostracion de datos de Lechuga."""
        self._lechuga_service.mostrar_datos(cultivo)

    def _mostrar_datos_zanahoria(self, cultivo) -> None:
        """Handler para mostracion de datos de Zanahoria."""
        self._zanahoria_service.mostrar_datos(cultivo)

    def _crecer_pino(self, cultivo) -> None:
        """Handler para crecimiento de Pino."""
        self._pino_service.crecer(cultivo)

    def _crecer_olivo(self, cultivo) -> None:
        """Handler para crecimiento de Olivo."""
        self._olivo_service.crecer(cultivo)

    def _obtener_servicio_por_tipo(self, tipo):
        """Obtiene el servicio apropiado segun el tipo de cultivo."""
        from python_forestacion.entidades.cultivos.pino import Pino
        from python_forestacion.entidades.cultivos.olivo import Olivo
        from python_forestacion.entidades.cultivos.lechuga import Lechuga
        from python_forestacion.entidades.cultivos.zanahoria import Zanahoria

        servicios = {
            Pino: self._pino_service,
            Olivo: self._olivo_service,
            Lechuga: self._lechuga_service,
            Zanahoria: self._zanahoria_service
        }
        return servicios.get(tipo)

# ==============================================================================
# ARCHIVO 48/60: lechuga_service.py
# Directorio: servicios/cultivos
# Ruta completa: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/servicios/cultivos/lechuga_service.py
# ==============================================================================

"""
Servicio para operaciones con Lechugas.

Segun US-006 y US-TECH-004: Lechuga usa AbsorcionConstanteStrategy
con 1L constante todo el año.
"""

from typing import TYPE_CHECKING
from python_forestacion.servicios.cultivos.cultivo_service import CultivoService
from python_forestacion.patrones.strategy.impl.absorcion_constante_strategy import (
    AbsorcionConstanteStrategy
)
from python_forestacion.constantes import ABSORCION_CONSTANTE_LECHUGA

if TYPE_CHECKING:
    from python_forestacion.entidades.cultivos.lechuga import Lechuga


class LechugaService(CultivoService):
    """
    Servicio para operaciones especificas con Lechugas.

    Las lechugas absorben una cantidad constante de agua (1L) independientemente
    de la temporada o condiciones ambientales.
    """

    def __init__(self):
        """
        Inicializa el servicio de Lechuga con estrategia constante.

        Inyeccion de dependencias: AbsorcionConstanteStrategy se inyecta
        en el constructor (patron Strategy).
        """
        super().__init__(
            estrategia_absorcion=AbsorcionConstanteStrategy(
                cantidad_constante=ABSORCION_CONSTANTE_LECHUGA
            )
        )

    def mostrar_datos(self, lechuga: 'Lechuga') -> None:
        """
        Muestra los datos de la lechuga en consola.

        Args:
            lechuga: Lechuga a mostrar.
        """
        print(f"[LECHUGA]")
        print(f"  Variedad: {lechuga.get_variedad()}")
        print(f"  Invernadero: {'Si' if lechuga.get_invernadero() else 'No'}")
        super().mostrar_datos(lechuga)

# ==============================================================================
# ARCHIVO 49/60: olivo_service.py
# Directorio: servicios/cultivos
# Ruta completa: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/servicios/cultivos/olivo_service.py
# ==============================================================================

"""
Servicio para operaciones con Olivos.

Segun US-005 y US-TECH-004: Olivo usa AbsorcionSeasonalStrategy
(5L en verano, 2L en invierno) y crece 0.01m por riego.
"""

from typing import TYPE_CHECKING
from python_forestacion.servicios.cultivos.arbol_service import ArbolService
from python_forestacion.patrones.strategy.impl.absorcion_seasonal_strategy import (
    AbsorcionSeasonalStrategy
)
from python_forestacion.constantes import CRECIMIENTO_OLIVO_POR_RIEGO

if TYPE_CHECKING:
    from python_forestacion.entidades.cultivos.olivo import Olivo


class OlivoService(ArbolService):
    """
    Servicio para operaciones especificas con Olivos.

    Los olivos absorben agua de forma seasonal y crecen 0.01m por riego.
    """

    def __init__(self):
        """
        Inicializa el servicio de Olivo con estrategia seasonal.

        Inyeccion de dependencias: AbsorcionSeasonalStrategy se inyecta
        en el constructor (patron Strategy).
        """
        super().__init__(
            estrategia_absorcion=AbsorcionSeasonalStrategy(),
            crecimiento_por_riego=CRECIMIENTO_OLIVO_POR_RIEGO
        )

    def mostrar_datos(self, olivo: 'Olivo') -> None:
        """
        Muestra los datos del olivo en consola.

        Args:
            olivo: Olivo a mostrar.
        """
        print(f"[OLIVO]")
        print(f"  Tipo Aceituna: {olivo.get_tipo_aceituna().value}")
        super().mostrar_datos(olivo)

# ==============================================================================
# ARCHIVO 50/60: pino_service.py
# Directorio: servicios/cultivos
# Ruta completa: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/servicios/cultivos/pino_service.py
# ==============================================================================

"""
Servicio para operaciones con Pinos.

Segun US-004 y US-TECH-004: Pino usa AbsorcionSeasonalStrategy
(5L en verano, 2L en invierno) y crece 0.10m por riego.
"""

from typing import TYPE_CHECKING
from python_forestacion.servicios.cultivos.arbol_service import ArbolService
from python_forestacion.patrones.strategy.impl.absorcion_seasonal_strategy import (
    AbsorcionSeasonalStrategy
)
from python_forestacion.constantes import CRECIMIENTO_PINO_POR_RIEGO

if TYPE_CHECKING:
    from python_forestacion.entidades.cultivos.pino import Pino


class PinoService(ArbolService):
    """
    Servicio para operaciones especificas con Pinos.

    Los pinos absorben agua de forma seasonal (mas en verano, menos en invierno)
    y crecen 0.10m por cada riego.
    """

    def __init__(self):
        """
        Inicializa el servicio de Pino con estrategia seasonal.

        Inyeccion de dependencias: AbsorcionSeasonalStrategy se inyecta
        en el constructor (patron Strategy).
        """
        super().__init__(
            estrategia_absorcion=AbsorcionSeasonalStrategy(),
            crecimiento_por_riego=CRECIMIENTO_PINO_POR_RIEGO
        )

    def mostrar_datos(self, pino: 'Pino') -> None:
        """
        Muestra los datos del pino en consola.

        Args:
            pino: Pino a mostrar.
        """
        print(f"[PINO]")
        print(f"  Variedad: {pino.get_variedad()}")
        super().mostrar_datos(pino)

# ==============================================================================
# ARCHIVO 51/60: zanahoria_service.py
# Directorio: servicios/cultivos
# Ruta completa: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/servicios/cultivos/zanahoria_service.py
# ==============================================================================

"""
Servicio para operaciones con Zanahorias.

Segun US-007 y US-TECH-004: Zanahoria usa AbsorcionConstanteStrategy
con 2L constante todo el año.
"""

from typing import TYPE_CHECKING
from python_forestacion.servicios.cultivos.cultivo_service import CultivoService
from python_forestacion.patrones.strategy.impl.absorcion_constante_strategy import (
    AbsorcionConstanteStrategy
)
from python_forestacion.constantes import ABSORCION_CONSTANTE_ZANAHORIA

if TYPE_CHECKING:
    from python_forestacion.entidades.cultivos.zanahoria import Zanahoria


class ZanahoriaService(CultivoService):
    """
    Servicio para operaciones especificas con Zanahorias.

    Las zanahorias absorben una cantidad constante de agua (2L) independientemente
    de la temporada o condiciones ambientales.
    """

    def __init__(self):
        """
        Inicializa el servicio de Zanahoria con estrategia constante.

        Inyeccion de dependencias: AbsorcionConstanteStrategy se inyecta
        en el constructor (patron Strategy).
        """
        super().__init__(
            estrategia_absorcion=AbsorcionConstanteStrategy(
                cantidad_constante=ABSORCION_CONSTANTE_ZANAHORIA
            )
        )

    def mostrar_datos(self, zanahoria: 'Zanahoria') -> None:
        """
        Muestra los datos de la zanahoria en consola.

        Args:
            zanahoria: Zanahoria a mostrar.
        """
        print(f"[ZANAHORIA]")
        print(f"  Baby Carrot: {'Si' if zanahoria.get_baby_carrot() else 'No'}")
        print(f"  Invernadero: {'Si' if zanahoria.get_invernadero() else 'No'}")
        super().mostrar_datos(zanahoria)


################################################################################
# DIRECTORIO: servicios/negocio
################################################################################

# ==============================================================================
# ARCHIVO 52/60: __init__.py
# Directorio: servicios/negocio
# Ruta completa: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/servicios/negocio/__init__.py
# ==============================================================================

"""Paquete de servicios de negocio de alto nivel."""

from python_forestacion.servicios.negocio.paquete import Paquete
from python_forestacion.servicios.negocio.fincas_service import FincasService

__all__ = [
    "Paquete",
    "FincasService",
]

# ==============================================================================
# ARCHIVO 53/60: fincas_service.py
# Directorio: servicios/negocio
# Ruta completa: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/servicios/negocio/fincas_service.py
# ==============================================================================

"""
Servicio de alto nivel para operaciones de fincas.

Segun US-018 a US-020: Proporciona operaciones de negocio complejas
como cosecha tipada y fumigacion.
"""

from typing import Type, TypeVar, List, TYPE_CHECKING
from python_forestacion.servicios.negocio.paquete import Paquete

if TYPE_CHECKING:
    from python_forestacion.entidades.terrenos.plantacion import Plantacion
    from python_forestacion.entidades.cultivos.cultivo import Cultivo

T = TypeVar('T')


class FincasService:
    """
    Servicio de alto nivel para operaciones de fincas.

    Proporciona operaciones complejas que involucran multiples entidades
    y servicios, como cosecha tipada y fumigacion.
    """

    def cosechar_por_tipo(
        self,
        plantacion: 'Plantacion',
        tipo_cultivo: Type[T]
    ) -> Paquete[T]:
        """
        Cosecha cultivos de un tipo especifico en un paquete tipado.

        Segun US-019: Permite cosechar selectivamente por tipo de cultivo
        usando Generics para tipo-seguridad.

        Args:
            plantacion: Plantacion de donde cosechar.
            tipo_cultivo: Clase del tipo de cultivo a cosechar (ej: Pino).

        Returns:
            Paquete[T] con cultivos cosechados del tipo especificado.

        Examples:
            >>> from python_forestacion.entidades.cultivos.pino import Pino
            >>> paquete = fincas_service.cosechar_por_tipo(plantacion, Pino)
            >>> print(f"Cosechados {paquete.obtener_cantidad()} pinos")
        """
        paquete = Paquete[T]()

        for cultivo in plantacion.get_cultivos():
            if isinstance(cultivo, tipo_cultivo):
                paquete.agregar(cultivo)

        return paquete

    def fumigar_plantacion(
        self,
        plantacion: 'Plantacion',
        plaguicida: str
    ) -> None:
        """
        Fumiga toda la plantacion con un plaguicida.

        Segun US-020: Aplica plaguicida a todos los cultivos de la plantacion.

        Args:
            plantacion: Plantacion a fumigar.
            plaguicida: Nombre del plaguicida a aplicar.
        """
        cantidad_cultivos = len(plantacion.get_cultivos())

        if cantidad_cultivos == 0:
            print("[INFO] No hay cultivos para fumigar")
            return

        print(f"\n[FUMIGACION]")
        print(f"  Plaguicida: {plaguicida}")
        print(f"  Cultivos fumigados: {cantidad_cultivos}")
        print(f"  Plantacion: {plantacion.get_nombre()}")

    def mostrar_contenido_paquete(
        self,
        paquete: Paquete['Cultivo'],
        nombre_tipo: str
    ) -> None:
        """
        Muestra el contenido de un paquete de cultivos.

        Args:
            paquete: Paquete con cultivos.
            nombre_tipo: Nombre del tipo de cultivo (para display).
        """
        print(f"\n[PAQUETE DE {nombre_tipo.upper()}]")
        print(f"  Cantidad: {paquete.obtener_cantidad()}")

        if not paquete.esta_vacio():
            from python_forestacion.servicios.cultivos.cultivo_service_registry import (
                CultivoServiceRegistry
            )
            registry = CultivoServiceRegistry.get_instance()

            print(f"  Contenido:")
            for i, cultivo in enumerate(paquete.obtener_items(), 1):
                print(f"\n  {nombre_tipo} #{i}:")
                registry.mostrar_datos(cultivo)

# ==============================================================================
# ARCHIVO 54/60: paquete.py
# Directorio: servicios/negocio
# Ruta completa: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/servicios/negocio/paquete.py
# ==============================================================================

"""
Clase generica Paquete para empaquetado tipado de cultivos.

Segun US-019: Permite cosechar y empaquetar cultivos de forma tipo-segura
usando Generics.
"""

from typing import TypeVar, Generic, List

T = TypeVar('T')


class Paquete(Generic[T]):
    """
    Contenedor generico para empaquetar items de un tipo especifico.

    Usa Generics para garantizar tipo-seguridad en tiempo de compilacion.
    Util para empaquetar cultivos cosechados del mismo tipo.

    Type Parameters:
        T: Tipo de items que contiene el paquete.

    Attributes:
        _items: Lista de items empaquetados.

    Examples:
        >>> paquete_pinos = Paquete[Pino]()
        >>> paquete_pinos.agregar(pino1)
        >>> paquete_pinos.agregar(pino2)
        >>> print(paquete_pinos.obtener_cantidad())
        2
    """

    def __init__(self):
        """
        Inicializa un paquete vacio.
        """
        self._items: List[T] = []

    def agregar(self, item: T) -> None:
        """
        Agrega un item al paquete.

        Args:
            item: Item a agregar (tipo T).
        """
        self._items.append(item)

    def obtener_items(self) -> List[T]:
        """
        Obtiene todos los items del paquete.

        Returns:
            Lista de items empaquetados.
        """
        return self._items

    def obtener_cantidad(self) -> int:
        """
        Obtiene la cantidad de items en el paquete.

        Returns:
            Numero de items.
        """
        return len(self._items)

    def esta_vacio(self) -> bool:
        """
        Verifica si el paquete esta vacio.

        Returns:
            True si no tiene items, False en caso contrario.
        """
        return len(self._items) == 0


################################################################################
# DIRECTORIO: servicios/personal
################################################################################

# ==============================================================================
# ARCHIVO 55/60: __init__.py
# Directorio: servicios/personal
# Ruta completa: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/servicios/personal/__init__.py
# ==============================================================================

"""Paquete de servicios de personal."""

from python_forestacion.servicios.personal.trabajador_service import TrabajadorService

__all__ = [
    "TrabajadorService",
]

# ==============================================================================
# ARCHIVO 56/60: trabajador_service.py
# Directorio: servicios/personal
# Ruta completa: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/servicios/personal/trabajador_service.py
# ==============================================================================

"""
Servicio para operaciones con Trabajadores.

Segun US-014 a US-017: Gestiona trabajadores, valida apto medico,
ejecuta tareas con herramientas y controla certificaciones.
"""

from datetime import date
from typing import TYPE_CHECKING, List

if TYPE_CHECKING:
    from python_forestacion.entidades.personal.trabajador import Trabajador
    from python_forestacion.entidades.personal.apto_medico import AptoMedico
    from python_forestacion.entidades.personal.tarea import Tarea
    from python_forestacion.entidades.personal.herramienta import Herramienta


class TrabajadorService:
    """
    Servicio para operaciones con trabajadores agricolas.

    Proporciona funcionalidad para gestionar trabajadores, validar apto medico,
    asignar y ejecutar tareas con herramientas certificadas.
    """

    def crear_trabajador(
        self,
        dni: int,
        nombre: str,
        apto_medico: 'AptoMedico' = None
    ) -> 'Trabajador':
        """
        Crea un trabajador con sus datos basicos.

        Args:
            dni: Documento Nacional de Identidad.
            nombre: Nombre completo del trabajador.
            apto_medico: Certificado medico (opcional).

        Returns:
            Trabajador creado.

        Raises:
            ValueError: Si DNI es negativo.
        """
        from python_forestacion.entidades.personal.trabajador import Trabajador

        return Trabajador(
            dni=dni,
            nombre=nombre,
            tareas=[],
            apto_medico=apto_medico
        )

    def asignar_apto_medico(
        self,
        trabajador: 'Trabajador',
        fecha_emision: date,
        observaciones: str = ""
    ) -> None:
        """
        Asigna un apto medico al trabajador.

        Segun US-014: El apto medico es obligatorio para trabajar.

        Args:
            trabajador: Trabajador al que asignar el apto.
            fecha_emision: Fecha de emision del certificado.
            observaciones: Observaciones medicas (opcional).
        """
        from python_forestacion.entidades.personal.apto_medico import AptoMedico

        apto = AptoMedico(
            fecha_emision=fecha_emision,
            observaciones=observaciones
        )
        trabajador.set_apto_medico(apto)
        print(f"[INFO] Apto medico asignado a {trabajador.get_nombre()}")

    def asignar_tarea(
        self,
        trabajador: 'Trabajador',
        tarea: 'Tarea'
    ) -> None:
        """
        Asigna una tarea al trabajador.

        Args:
            trabajador: Trabajador al que asignar la tarea.
            tarea: Tarea a asignar.
        """
        trabajador.agregar_tarea(tarea)
        print(f"[INFO] Tarea {tarea.get_id_tarea()} asignada a {trabajador.get_nombre()}")

    def trabajar(
        self,
        trabajador: 'Trabajador',
        fecha_actual: date,
        herramienta: 'Herramienta' = None
    ) -> bool:
        """
        Ejecuta las tareas pendientes del trabajador.

        Segun US-015 y US-017: El trabajador necesita apto medico para trabajar.
        Las tareas se ejecutan en orden descendente por ID.

        Args:
            trabajador: Trabajador que va a trabajar.
            fecha_actual: Fecha en que se ejecutan las tareas.
            herramienta: Herramienta a usar (opcional).

        Returns:
            True si pudo trabajar, False si no tiene apto medico.
        """
        # Validar apto medico
        if not trabajador.tiene_apto_medico():
            print(f"[ERROR] {trabajador.get_nombre()} no tiene apto medico vigente")
            return False

        # Obtener tareas pendientes ordenadas por ID descendente
        tareas_ordenadas = trabajador.obtener_tareas_ordenadas_por_id(descendente=True)
        tareas_pendientes = [t for t in tareas_ordenadas if t.esta_pendiente()]

        if not tareas_pendientes:
            print(f"[INFO] {trabajador.get_nombre()} no tiene tareas pendientes")
            return True

        # Ejecutar tareas
        print(f"\n[TRABAJADOR: {trabajador.get_nombre()}]")
        print(f"  DNI: {trabajador.get_dni()}")
        print(f"  Apto Medico: Vigente (desde {trabajador.get_apto_medico().get_fecha_emision()})")

        if herramienta:
            print(f"  Herramienta: {herramienta.get_nombre()}")
            print(f"  Certificacion H&S: {herramienta.get_certificacion_seguridad()}")

        print(f"\n  Ejecutando {len(tareas_pendientes)} tarea(s):")

        for tarea in tareas_pendientes:
            if tarea.get_fecha_programada() <= fecha_actual:
                print(f"    - Tarea {tarea.get_id_tarea()}: {tarea.get_descripcion()}")
                tarea.marcar_completada()
            else:
                print(f"    - Tarea {tarea.get_id_tarea()}: Aun no programada")

        print(f"  [OK] Tareas completadas")
        return True

    def mostrar_tareas(self, trabajador: 'Trabajador') -> None:
        """
        Muestra todas las tareas del trabajador.

        Args:
            trabajador: Trabajador cuyas tareas mostrar.
        """
        print(f"\n[TAREAS DE {trabajador.get_nombre()}]")

        if not trabajador.get_tareas():
            print("  No tiene tareas asignadas")
            return

        tareas_ordenadas = trabajador.obtener_tareas_ordenadas_por_id(descendente=True)

        for tarea in tareas_ordenadas:
            estado = "COMPLETADA" if not tarea.esta_pendiente() else "PENDIENTE"
            print(f"  ID {tarea.get_id_tarea()}: {tarea.get_descripcion()}")
            print(f"    Estado: {estado}")
            print(f"    Fecha: {tarea.get_fecha_programada()}")
            if tarea.get_herramienta():
                print(f"    Herramienta: {tarea.get_herramienta().get_nombre()}")

    def crear_herramienta(
        self,
        id_herramienta: int,
        nombre: str,
        certificacion_seguridad: str
    ) -> 'Herramienta':
        """
        Crea una herramienta certificada.

        Segun US-016: Herramientas tienen ID, nombre y certificacion H&S.

        Args:
            id_herramienta: Identificador unico.
            nombre: Nombre de la herramienta.
            certificacion_seguridad: Certificacion de higiene y seguridad.

        Returns:
            Herramienta creada.

        Raises:
            ValueError: Si id_herramienta es negativo.
        """
        from python_forestacion.entidades.personal.herramienta import Herramienta

        return Herramienta(
            id_herramienta=id_herramienta,
            nombre=nombre,
            certificacion_seguridad=certificacion_seguridad
        )

    def crear_tarea(
        self,
        id_tarea: int,
        fecha_programada: date,
        descripcion: str,
        herramienta: 'Herramienta' = None
    ) -> 'Tarea':
        """
        Crea una tarea para asignar a un trabajador.

        Args:
            id_tarea: Identificador unico de la tarea.
            fecha_programada: Fecha en que debe ejecutarse.
            descripcion: Descripcion de la tarea.
            herramienta: Herramienta requerida (opcional).

        Returns:
            Tarea creada.

        Raises:
            ValueError: Si id_tarea es negativo.
        """
        from python_forestacion.entidades.personal.tarea import Tarea

        return Tarea(
            id_tarea=id_tarea,
            fecha_programada=fecha_programada,
            descripcion=descripcion,
            herramienta=herramienta
        )

    def validar_puede_trabajar(self, trabajador: 'Trabajador') -> bool:
        """
        Valida si un trabajador puede trabajar.

        Args:
            trabajador: Trabajador a validar.

        Returns:
            True si tiene apto medico, False en caso contrario.
        """
        return trabajador.tiene_apto_medico()

    def obtener_trabajadores_habilitados(
        self,
        trabajadores: List['Trabajador']
    ) -> List['Trabajador']:
        """
        Filtra trabajadores que tienen apto medico vigente.

        Args:
            trabajadores: Lista de trabajadores a filtrar.

        Returns:
            Lista de trabajadores habilitados para trabajar.
        """
        return [t for t in trabajadores if t.tiene_apto_medico()]

    def obtener_trabajadores_con_tareas_pendientes(
        self,
        trabajadores: List['Trabajador']
    ) -> List['Trabajador']:
        """
        Filtra trabajadores que tienen tareas pendientes.

        Args:
            trabajadores: Lista de trabajadores a filtrar.

        Returns:
            Lista de trabajadores con tareas pendientes.
        """
        return [t for t in trabajadores if t.tiene_tareas_pendientes()]


################################################################################
# DIRECTORIO: servicios/terrenos
################################################################################

# ==============================================================================
# ARCHIVO 57/60: __init__.py
# Directorio: servicios/terrenos
# Ruta completa: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/servicios/terrenos/__init__.py
# ==============================================================================

"""Paquete de servicios de terrenos."""

from python_forestacion.servicios.terrenos.tierra_service import TierraService
from python_forestacion.servicios.terrenos.plantacion_service import PlantacionService
from python_forestacion.servicios.terrenos.registro_forestal_service import (
    RegistroForestalService
)

__all__ = [
    "TierraService",
    "PlantacionService",
    "RegistroForestalService",
]

# ==============================================================================
# ARCHIVO 58/60: plantacion_service.py
# Directorio: servicios/terrenos
# Ruta completa: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/servicios/terrenos/plantacion_service.py
# ==============================================================================

"""
Servicio para operaciones con Plantacion.

Segun US-002, US-008 y US-TECH-002: PlantacionService usa CultivoFactory
para plantar cultivos, valida superficie disponible y gestiona riego.
"""

from datetime import date
from typing import TYPE_CHECKING

from python_forestacion.patrones.factory.cultivo_factory import CultivoFactory
from python_forestacion.excepciones.superficie_insuficiente_exception import (
    SuperficieInsuficienteException
)
from python_forestacion.excepciones.agua_agotada_exception import (
    AguaAgotadaException
)
from python_forestacion.constantes import AGUA_MINIMA

if TYPE_CHECKING:
    from python_forestacion.entidades.terrenos.plantacion import Plantacion
    from python_forestacion.entidades.cultivos.cultivo import Cultivo


class PlantacionService:
    """
    Servicio para operaciones con plantaciones.

    Este servicio es responsable de plantar cultivos usando Factory Method,
    regar cultivos, validar superficie y gestionar el agua disponible.

    Segun US-TECH-002: El metodo plantar() usa CultivoFactory internamente,
    por lo que el cliente NO conoce las clases concretas de cultivos.
    """

    def plantar(
        self,
        plantacion: 'Plantacion',
        especie: str,
        cantidad: int
    ) -> None:
        """
        Planta cultivos en la plantacion usando Factory Method.

        Este metodo usa CultivoFactory para crear cultivos sin que el cliente
        conozca las clases concretas. Valida que haya suficiente superficie
        disponible antes de plantar.

        Args:
            plantacion: Plantacion donde plantar.
            especie: Nombre de la especie (Pino, Olivo, Lechuga, Zanahoria).
            cantidad: Cantidad de cultivos a plantar.

        Raises:
            SuperficieInsuficienteException: Si no hay suficiente superficie.
            ValueError: Si especie es desconocida (lanzada por Factory).
            ValueError: Si cantidad es menor o igual a 0.
        """
        if cantidad <= 0:
            raise ValueError("La cantidad debe ser mayor a 0")

        # Crear UN cultivo usando Factory para obtener la superficie
        cultivo_temporal = CultivoFactory.crear_cultivo(especie)
        superficie_por_cultivo = cultivo_temporal.get_superficie()

        # Calcular superficie total requerida
        superficie_requerida = superficie_por_cultivo * cantidad

        # Validar superficie disponible
        superficie_disponible = plantacion.get_superficie_disponible()
        if superficie_requerida > superficie_disponible:
            raise SuperficieInsuficienteException(
                superficie_requerida=superficie_requerida,
                superficie_disponible=superficie_disponible
            )

        # Plantar cultivos usando Factory Method
        for _ in range(cantidad):
            # Cada cultivo se crea via Factory (patron Factory Method)
            cultivo = CultivoFactory.crear_cultivo(especie)
            plantacion.agregar_cultivo(cultivo)

        print(f"[INFO] Se plantaron {cantidad} {especie}(s) exitosamente")

    def regar(
        self,
        plantacion: 'Plantacion',
        fecha: date,
        temperatura: float,
        humedad: float
    ) -> None:
        """
        Riega todos los cultivos de la plantacion.

        Calcula el agua total necesaria, valida disponibilidad y
        riega todos los cultivos. Usa el registry para absorcion.

        Args:
            plantacion: Plantacion a regar.
            fecha: Fecha actual para calculo seasonal.
            temperatura: Temperatura ambiente en grados Celsius.
            humedad: Humedad ambiente en porcentaje.

        Raises:
            AguaAgotadaException: Si no hay suficiente agua disponible.
        """
        from python_forestacion.servicios.cultivos.cultivo_service_registry import (
            CultivoServiceRegistry
        )

        cultivos = plantacion.get_cultivos()
        if not cultivos:
            print("[INFO] No hay cultivos para regar")
            return

        # Obtener instancia unica del registry (Singleton)
        registry = CultivoServiceRegistry.get_instance()

        # Calcular agua total necesaria
        agua_total_necesaria = 0
        for cultivo in cultivos:
            # El registry determina cuanto agua absorbe cada cultivo
            agua_cultivo = registry.calcular_absorcion_previa(
                cultivo=cultivo,
                fecha=fecha,
                temperatura=temperatura,
                humedad=humedad
            )
            agua_total_necesaria += agua_cultivo

        # Validar agua disponible
        agua_disponible = plantacion.get_agua_disponible()
        if agua_disponible < agua_total_necesaria:
            raise AguaAgotadaException(
                agua_disponible=agua_disponible,
                agua_requerida=agua_total_necesaria
            )

        # Regar cultivos
        agua_consumida = 0
        for cultivo in cultivos:
            agua_absorbida = registry.absorber_agua(
                cultivo=cultivo,
                fecha=fecha,
                temperatura=temperatura,
                humedad=humedad
            )
            agua_consumida += agua_absorbida

        # Actualizar agua disponible
        plantacion.set_agua_disponible(agua_disponible - agua_consumida)

        print(f"[INFO] Riego completado. Agua consumida: {agua_consumida}L")
        print(f"[INFO] Agua restante: {plantacion.get_agua_disponible()}L")

    def validar_agua_suficiente(self, plantacion: 'Plantacion') -> bool:
        """
        Valida si hay suficiente agua para operaciones.

        Args:
            plantacion: Plantacion a validar.

        Returns:
            True si hay suficiente agua, False en caso contrario.
        """
        return plantacion.get_agua_disponible() >= AGUA_MINIMA

    def mostrar_estado(self, plantacion: 'Plantacion') -> None:
        """
        Muestra el estado actual de la plantacion.

        Args:
            plantacion: Plantacion a mostrar.
        """
        print(f"\n[PLANTACION: {plantacion.get_nombre()}]")
        print(f"  Superficie Total: {plantacion.get_superficie()}m²")
        print(f"  Superficie Ocupada: {plantacion.get_superficie_ocupada():.2f}m²")
        print(f"  Superficie Disponible: {plantacion.get_superficie_disponible():.2f}m²")
        print(f"  Agua Disponible: {plantacion.get_agua_disponible()}L")
        print(f"  Cultivos Plantados: {len(plantacion.get_cultivos())}")
        print(f"  Trabajadores Asignados: {len(plantacion.get_trabajadores())}")

# ==============================================================================
# ARCHIVO 59/60: registro_forestal_service.py
# Directorio: servicios/terrenos
# Ruta completa: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/servicios/terrenos/registro_forestal_service.py
# ==============================================================================

"""
Servicio para operaciones con RegistroForestal.

Segun US-003 y US-021 a US-023: Permite crear, persistir y recuperar
registros forestales usando serializacion con Pickle.
"""

import pickle
import os
from typing import TYPE_CHECKING, Optional

from python_forestacion.excepciones.persistencia_exception import (
    PersistenciaException
)
from python_forestacion.constantes import (
    DIRECTORIO_DATOS,
    EXTENSION_ARCHIVO_DATOS
)

if TYPE_CHECKING:
    from python_forestacion.entidades.terrenos.registro_forestal import (
        RegistroForestal
    )
    from python_forestacion.entidades.terrenos.tierra import Tierra
    from python_forestacion.entidades.terrenos.plantacion import Plantacion


class RegistroForestalService:
    """
    Servicio para operaciones con registros forestales.

    Proporciona funcionalidad para crear, persistir y recuperar registros
    forestales usando serializacion con Pickle.
    """

    def crear_registro(
        self,
        id_padron: int,
        tierra: 'Tierra',
        plantacion: 'Plantacion',
        propietario: str,
        avaluo: float
    ) -> 'RegistroForestal':
        """
        Crea un registro forestal completo.

        Args:
            id_padron: Numero de padron unico.
            tierra: Terreno asociado.
            plantacion: Plantacion asociada.
            propietario: Nombre del propietario.
            avaluo: Avaluo fiscal.

        Returns:
            RegistroForestal creado.

        Raises:
            ValueError: Si avaluo es negativo.
            ValueError: Si id_padron es negativo.
        """
        from python_forestacion.entidades.terrenos.registro_forestal import (
            RegistroForestal
        )

        return RegistroForestal(
            id_padron=id_padron,
            tierra=tierra,
            plantacion=plantacion,
            propietario=propietario,
            avaluo=avaluo
        )

    def guardar(
        self,
        registro: 'RegistroForestal',
        directorio: str = DIRECTORIO_DATOS
    ) -> str:
        """
        Persiste un registro forestal en disco usando Pickle.

        Segun US-021: El archivo se guarda como {propietario}.dat en el
        directorio especificado.

        Args:
            registro: Registro a persistir.
            directorio: Directorio donde guardar (default: data/).

        Returns:
            Ruta completa del archivo guardado.

        Raises:
            PersistenciaException: Si ocurre un error al guardar.
        """
        try:
            # Crear directorio si no existe
            os.makedirs(directorio, exist_ok=True)

            # Generar nombre de archivo: {propietario}.dat
            propietario = registro.get_propietario()
            nombre_archivo = f"{propietario}{EXTENSION_ARCHIVO_DATOS}"
            ruta_completa = os.path.join(directorio, nombre_archivo)

            # Serializar con Pickle
            with open(ruta_completa, 'wb') as archivo:
                pickle.dump(registro, archivo)

            print(f"[INFO] Registro guardado exitosamente en: {ruta_completa}")
            return ruta_completa

        except Exception as e:
            raise PersistenciaException(
                archivo=ruta_completa if 'ruta_completa' in locals() else "desconocido",
                operacion="guardar",
                detalle=str(e)
            )

    def cargar(
        self,
        propietario: str,
        directorio: str = DIRECTORIO_DATOS
    ) -> Optional['RegistroForestal']:
        """
        Recupera un registro forestal desde disco.

        Segun US-022: Lee el archivo {propietario}.dat y deserializa el registro.

        Args:
            propietario: Nombre del propietario del registro.
            directorio: Directorio donde buscar (default: data/).

        Returns:
            RegistroForestal recuperado o None si no existe.

        Raises:
            PersistenciaException: Si ocurre un error al cargar.
        """
        nombre_archivo = f"{propietario}{EXTENSION_ARCHIVO_DATOS}"
        ruta_completa = os.path.join(directorio, nombre_archivo)

        try:
            # Verificar si archivo existe
            if not os.path.exists(ruta_completa):
                print(f"[INFO] No se encontro registro para: {propietario}")
                return None

            # Deserializar con Pickle
            with open(ruta_completa, 'rb') as archivo:
                registro = pickle.load(archivo)

            print(f"[INFO] Registro cargado exitosamente desde: {ruta_completa}")
            return registro

        except Exception as e:
            raise PersistenciaException(
                archivo=ruta_completa,
                operacion="cargar",
                detalle=str(e)
            )

    def existe_registro(
        self,
        propietario: str,
        directorio: str = DIRECTORIO_DATOS
    ) -> bool:
        """
        Verifica si existe un registro guardado para un propietario.

        Args:
            propietario: Nombre del propietario.
            directorio: Directorio donde buscar (default: data/).

        Returns:
            True si existe el archivo, False en caso contrario.
        """
        nombre_archivo = f"{propietario}{EXTENSION_ARCHIVO_DATOS}"
        ruta_completa = os.path.join(directorio, nombre_archivo)
        return os.path.exists(ruta_completa)

# ==============================================================================
# ARCHIVO 60/60: tierra_service.py
# Directorio: servicios/terrenos
# Ruta completa: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/servicios/terrenos/tierra_service.py
# ==============================================================================

"""
Servicio para operaciones con Tierra.

Segun US-001: Permite crear tierras con plantaciones asociadas
y gestionar los datos catastrales.
"""

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from python_forestacion.entidades.terrenos.tierra import Tierra
    from python_forestacion.entidades.terrenos.plantacion import Plantacion


class TierraService:
    """
    Servicio para operaciones con terrenos forestales.

    Proporciona funcionalidad para crear y gestionar tierras con sus
    plantaciones asociadas.
    """

    def crear_tierra_con_plantacion(
        self,
        id_padron_catastral: int,
        superficie: float,
        domicilio: str,
        nombre_plantacion: str
    ) -> 'Tierra':
        """
        Crea una tierra con su plantacion asociada.

        Args:
            id_padron_catastral: Numero de padron catastral.
            superficie: Superficie del terreno en metros cuadrados.
            domicilio: Domicilio de ubicacion.
            nombre_plantacion: Nombre de la plantacion a crear.

        Returns:
            Tierra creada con plantacion asociada.

        Raises:
            ValueError: Si superficie es menor o igual a 0.
            ValueError: Si id_padron_catastral es negativo.
        """
        from python_forestacion.entidades.terrenos.tierra import Tierra
        from python_forestacion.entidades.terrenos.plantacion import Plantacion

        # Crear tierra
        tierra = Tierra(
            id_padron_catastral=id_padron_catastral,
            superficie=superficie,
            domicilio=domicilio
        )

        # Crear plantacion asociada con la misma superficie
        plantacion = Plantacion(
            nombre=nombre_plantacion,
            superficie=superficie
        )

        # Asociar plantacion a tierra
        tierra.set_finca(plantacion)

        return tierra

    def crear_tierra(
        self,
        id_padron_catastral: int,
        superficie: float,
        domicilio: str
    ) -> 'Tierra':
        """
        Crea una tierra sin plantacion asociada.

        Args:
            id_padron_catastral: Numero de padron catastral.
            superficie: Superficie del terreno en metros cuadrados.
            domicilio: Domicilio de ubicacion.

        Returns:
            Tierra creada.

        Raises:
            ValueError: Si superficie es menor o igual a 0.
            ValueError: Si id_padron_catastral es negativo.
        """
        from python_forestacion.entidades.terrenos.tierra import Tierra

        return Tierra(
            id_padron_catastral=id_padron_catastral,
            superficie=superficie,
            domicilio=domicilio
        )

    def mostrar_datos(self, tierra: 'Tierra') -> None:
        """
        Muestra los datos de la tierra en consola.

        Args:
            tierra: Tierra a mostrar.
        """
        print(f"\n[TIERRA]")
        print(f"  Padron Catastral: {tierra.get_id_padron_catastral()}")
        print(f"  Superficie: {tierra.get_superficie()}m²")
        print(f"  Domicilio: {tierra.get_domicilio()}")
        if tierra.get_finca():
            print(f"  Plantacion: {tierra.get_finca().get_nombre()}")


################################################################################
# FIN DEL INTEGRADOR FINAL
# Total de archivos: 60
# Generado: 2025-10-28 22:33:55
################################################################################



############################## Mi Main ############################## 

"""
Sistema de Gestion Forestal - Demo Completa.

Este archivo demuestra todas las funcionalidades del sistema:
- Patrones de diseno: Singleton, Factory, Observer, Strategy
- Gestion de cultivos y plantaciones
- Sistema de riego automatizado con threading
- Persistencia con Pickle
- Operaciones de negocio de alto nivel

Version: 1.0.0
Fecha: Octubre 2025
"""

import time
from datetime import date

import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

# Servicios
from python_forestacion.servicios.terrenos.tierra_service import TierraService
from python_forestacion.servicios.terrenos.plantacion_service import PlantacionService
from python_forestacion.servicios.terrenos.registro_forestal_service import (
    RegistroForestalService
)
from python_forestacion.servicios.personal.trabajador_service import TrabajadorService
from python_forestacion.servicios.negocio.fincas_service import FincasService
from python_forestacion.servicios.cultivos.cultivo_service_registry import (
    CultivoServiceRegistry
)

# Riego
from python_forestacion.riego.temperatura_reader_task import TemperaturaReaderTask
from python_forestacion.riego.humedad_reader_task import HumedadReaderTask
from python_forestacion.riego.control_riego_task import ControlRiegoTask

# Entidades (para tipos)
from python_forestacion.entidades.cultivos.pino import Pino
from python_forestacion.entidades.cultivos.olivo import Olivo

# Constantes
from python_forestacion.constantes import DURACION_SISTEMA_RIEGO


def main():
    """
    Funcion principal que demuestra el sistema completo.
    """
    print("=" * 60)
    print("SISTEMA DE GESTION FORESTAL")
    print("Version 1.0.0 - Octubre 2025")
    print("=" * 60)

    # =========================================================================
    # 1. PATRON SINGLETON - Instancia unica compartida
    # =========================================================================
    print("\n[1] PATRON SINGLETON")
    print("-" * 60)

    registry1 = CultivoServiceRegistry.get_instance()
    registry2 = CultivoServiceRegistry.get_instance()

    print(f"Registry 1 ID: {id(registry1)}")
    print(f"Registry 2 ID: {id(registry2)}")
    print(f"Son la misma instancia: {registry1 is registry2}")

    # =========================================================================
    # 2. CREAR TERRENO Y PLANTACION
    # =========================================================================
    print("\n[2] CREACION DE TERRENO Y PLANTACION")
    print("-" * 60)

    tierra_service = TierraService()
    terreno = tierra_service.crear_tierra_con_plantacion(
        id_padron_catastral=1,
        superficie=10000.0,
        domicilio="Agrelo, Mendoza",
        nombre_plantacion="Finca del Madero"
    )

    plantacion = terreno.get_finca()
    print(f"[OK] Terreno creado: Padron {terreno.get_id_padron_catastral()}")
    print(f"[OK] Plantacion creada: {plantacion.get_nombre()}")

    # =========================================================================
    # 3. PATRON FACTORY METHOD - Plantar cultivos
    # =========================================================================
    print("\n[3] PATRON FACTORY METHOD - Plantacion")
    print("-" * 60)

    plantacion_service = PlantacionService()

    # El cliente NO conoce clases concretas, solo usa especies
    plantacion_service.plantar(plantacion, "Pino", 5)
    plantacion_service.plantar(plantacion, "Olivo", 5)
    plantacion_service.plantar(plantacion, "Lechuga", 5)
    plantacion_service.plantar(plantacion, "Zanahoria", 5)

    plantacion_service.mostrar_estado(plantacion)

    # =========================================================================
    # 4. CREAR REGISTRO FORESTAL
    # =========================================================================
    print("\n[4] REGISTRO FORESTAL")
    print("-" * 60)

    registro_service = RegistroForestalService()
    registro = registro_service.crear_registro(
        id_padron=1,
        tierra=terreno,
        plantacion=plantacion,
        propietario="Juan Perez",
        avaluo=50309233.55
    )

    registro.mostrar_registro()

    # =========================================================================
    # 5. GESTION DE PERSONAL
    # =========================================================================
    print("\n[5] GESTION DE PERSONAL")
    print("-" * 60)

    trabajador_service = TrabajadorService()

    # Crear trabajador
    trabajador = trabajador_service.crear_trabajador(
        dni=12345678,
        nombre="Carlos Rodriguez"
    )

    # Asignar apto medico
    trabajador_service.asignar_apto_medico(
        trabajador=trabajador,
        fecha_emision=date(2025, 1, 15),
        observaciones="Apto para tareas agricolas"
    )

    # Crear herramienta
    herramienta = trabajador_service.crear_herramienta(
        id_herramienta=1,
        nombre="Pala",
        certificacion_seguridad="ISO-9001"
    )

    # Crear y asignar tareas
    tarea1 = trabajador_service.crear_tarea(
        id_tarea=101,
        fecha_programada=date.today(),
        descripcion="Regar sector norte",
        herramienta=herramienta
    )

    tarea2 = trabajador_service.crear_tarea(
        id_tarea=102,
        fecha_programada=date.today(),
        descripcion="Podar arboles",
        herramienta=None
    )

    trabajador_service.asignar_tarea(trabajador, tarea1)
    trabajador_service.asignar_tarea(trabajador, tarea2)

    # Ejecutar trabajo
    trabajador_service.trabajar(trabajador, date.today(), herramienta)

    # Asignar trabajador a plantacion
    plantacion.agregar_trabajador(trabajador)

    # =========================================================================
    # 6. PATRON OBSERVER + THREADING - Sistema de Riego
    # =========================================================================
    print("\n[6] PATRON OBSERVER + THREADING - Sistema de Riego")
    print("-" * 60)

    # Crear sensores (Observable[float])
    sensor_temperatura = TemperaturaReaderTask()
    sensor_humedad = HumedadReaderTask()

    # Crear controlador (Observer[float])
    controlador = ControlRiegoTask(
        sensor_temperatura=sensor_temperatura,
        sensor_humedad=sensor_humedad,
        plantacion=plantacion,
        plantacion_service=plantacion_service
    )

    print(f"[INFO] Iniciando sistema de riego por {DURACION_SISTEMA_RIEGO} segundos...")

    # Iniciar threads
    sensor_temperatura.start()
    sensor_humedad.start()
    controlador.start()

    # Esperar duracion configurada
    time.sleep(DURACION_SISTEMA_RIEGO)

    # Detener threads de forma segura
    print("\n[INFO] Deteniendo sistema de riego...")
    sensor_temperatura.detener()
    sensor_humedad.detener()
    controlador.detener()

    # Esperar a que terminen
    sensor_temperatura.join(timeout=2)
    sensor_humedad.join(timeout=2)
    controlador.join(timeout=2)

    print("[OK] Sistema de riego detenido")

    # =========================================================================
    # 7. PATRON STRATEGY - Absorcion diferenciada
    # =========================================================================
    print("\n[7] PATRON STRATEGY - Absorcion de Agua")
    print("-" * 60)

    print("\nAbsorcion manual de algunos cultivos:")
    registry = CultivoServiceRegistry.get_instance()

    for i, cultivo in enumerate(plantacion.get_cultivos()[:4], 1):
        agua_antes = cultivo.get_agua()
        agua_absorbida = registry.absorber_agua(
            cultivo=cultivo,
            fecha=date.today(),
            temperatura=25.0,
            humedad=45.0
        )
        print(f"  Cultivo {i}: +{agua_absorbida}L (total: {cultivo.get_agua()}L)")

    # =========================================================================
    # 8. OPERACIONES DE NEGOCIO - Cosecha y Fumigacion
    # =========================================================================
    print("\n[8] OPERACIONES DE NEGOCIO")
    print("-" * 60)

    fincas_service = FincasService()

    # Cosechar pinos (tipado)
    paquete_pinos = fincas_service.cosechar_por_tipo(plantacion, Pino)
    print(f"[COSECHA] Cosechados {paquete_pinos.obtener_cantidad()} Pinos")

    # Cosechar olivos (tipado)
    paquete_olivos = fincas_service.cosechar_por_tipo(plantacion, Olivo)
    print(f"[COSECHA] Cosechados {paquete_olivos.obtener_cantidad()} Olivos")

    # Fumigar plantacion
    fincas_service.fumigar_plantacion(plantacion, "Pesticida Organico XYZ")

    # =========================================================================
    # 9. MOSTRAR CULTIVOS CON REGISTRY
    # =========================================================================
    print("\n[9] MOSTRAR CULTIVOS (Registry Dispatch)")
    print("-" * 60)

    for i, cultivo in enumerate(plantacion.get_cultivos()[:4], 1):
        print(f"\nCultivo #{i}:")
        registry.mostrar_datos(cultivo)

    # =========================================================================
    # 10. PERSISTENCIA CON PICKLE
    # =========================================================================
    print("\n[10] PERSISTENCIA CON PICKLE")
    print("-" * 60)

    # Guardar registro
    archivo = registro_service.guardar(registro)
    print(f"[OK] Registro guardado en: {archivo}")

    # Cargar registro
    registro_cargado = registro_service.cargar("Juan Perez")
    if registro_cargado:
        print(f"[OK] Registro cargado exitosamente")
        print(f"     Propietario: {registro_cargado.get_propietario()}")
        print(f"     Avaluo: {registro_cargado.get_avaluo()}")

    # =========================================================================
    # RESUMEN FINAL
    # =========================================================================
    print("\n" + "=" * 60)
    print("RESUMEN DEL SISTEMA")
    print("=" * 60)
    print(f"Terreno:           Padron {terreno.get_id_padron_catastral()}")
    print(f"Plantacion:        {plantacion.get_nombre()}")
    print(f"Cultivos plantados: {len(plantacion.get_cultivos())}")
    print(f"Superficie ocupada: {plantacion.get_superficie_ocupada():.2f}m²")
    print(f"Agua disponible:   {plantacion.get_agua_disponible()}L")
    print(f"Trabajadores:      {len(plantacion.get_trabajadores())}")
    print(f"Propietario:       {registro.get_propietario()}")
    print(f"Avaluo:            ${registro.get_avaluo():,.2f}")

    print("\n" + "=" * 60)
    print("EJEMPLO COMPLETADO EXITOSAMENTE")
    print("=" * 60)


if __name__ == "__main__":
    main()