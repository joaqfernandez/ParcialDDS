"""
Entidad Zanahoria - Hortaliza con opcion baby carrot.

Segun US-007: Zanahoria es una hortaliza con opcion baby_carrot (boolean),
superficie de 0.1m² y agua inicial de 1L.
"""

from python_forestacion.entidades.cultivos.hortaliza import Hortaliza
from python_forestacion.constantes import (
    AGUA_INICIAL_ZANAHORIA,
    SUPERFICIE_ZANAHORIA
)


class Zanahoria(Hortaliza):
    """
    Entidad que representa un cultivo de Zanahoria.

    La zanahoria es una hortaliza de raiz que puede ser baby carrot.

    Attributes:
        _baby_carrot: Indica si es una zanahoria tipo baby carrot.
    """

    def __init__(self, baby_carrot: bool):
        """
        Inicializa una Zanahoria con su tipo.

        Args:
            baby_carrot: True si es baby carrot, False si es zanahoria normal.
        """
        super().__init__(
            agua=AGUA_INICIAL_ZANAHORIA,
            superficie=SUPERFICIE_ZANAHORIA,
            invernadero=False
        )
        self._baby_carrot = baby_carrot

    def get_baby_carrot(self) -> bool:
        """
        Obtiene si la zanahoria es tipo baby carrot.

        Returns:
            True si es baby carrot, False en caso contrario.
        """
        return self._baby_carrot

    def set_baby_carrot(self, baby_carrot: bool) -> None:
        """
        Establece si la zanahoria es tipo baby carrot.

        Args:
            baby_carrot: True para baby carrot, False para normal.
        """
        self._baby_carrot = baby_carrot