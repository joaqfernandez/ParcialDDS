"""
Archivo integrador generado automaticamente
Directorio: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/patrones/strategy
Fecha: 2025-10-28 22:33:55
Total de archivos integrados: 2
"""

# ================================================================================
# ARCHIVO 1/2: __init__.py
# Ruta: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/patrones/strategy/__init__.py
# ================================================================================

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

# ================================================================================
# ARCHIVO 2/2: absorcion_agua_strategy.py
# Ruta: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/patrones/strategy/absorcion_agua_strategy.py
# ================================================================================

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

