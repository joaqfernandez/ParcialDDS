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