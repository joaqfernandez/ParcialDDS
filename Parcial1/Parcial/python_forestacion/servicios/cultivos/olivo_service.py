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