"""
Archivo integrador generado automaticamente
Directorio: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/patrones/factory
Fecha: 2025-10-28 22:33:55
Total de archivos integrados: 2
"""

# ================================================================================
# ARCHIVO 1/2: __init__.py
# Ruta: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/patrones/factory/__init__.py
# ================================================================================

"""Paquete del patron Factory Method."""

from python_forestacion.patrones.factory.cultivo_factory import CultivoFactory

__all__ = [
    "CultivoFactory",
]

# ================================================================================
# ARCHIVO 2/2: cultivo_factory.py
# Ruta: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/patrones/factory/cultivo_factory.py
# ================================================================================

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

