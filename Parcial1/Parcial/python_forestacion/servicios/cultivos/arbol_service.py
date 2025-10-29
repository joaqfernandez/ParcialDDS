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