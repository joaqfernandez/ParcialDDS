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