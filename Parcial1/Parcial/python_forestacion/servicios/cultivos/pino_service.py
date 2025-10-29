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