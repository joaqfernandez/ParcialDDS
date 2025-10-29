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