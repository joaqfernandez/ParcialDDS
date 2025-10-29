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