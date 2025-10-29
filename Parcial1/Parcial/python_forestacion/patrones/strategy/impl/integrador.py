"""
Archivo integrador generado automaticamente
Directorio: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/patrones/strategy/impl
Fecha: 2025-10-28 22:33:55
Total de archivos integrados: 3
"""

# ================================================================================
# ARCHIVO 1/3: __init__.py
# Ruta: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/patrones/strategy/impl/__init__.py
# ================================================================================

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

# ================================================================================
# ARCHIVO 2/3: absorcion_constante_strategy.py
# Ruta: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/patrones/strategy/impl/absorcion_constante_strategy.py
# ================================================================================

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

# ================================================================================
# ARCHIVO 3/3: absorcion_seasonal_strategy.py
# Ruta: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/patrones/strategy/impl/absorcion_seasonal_strategy.py
# ================================================================================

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

