"""
Entidad Lechuga - Hortaliza de invernadero con variedad.

Segun US-006: Lechuga es una hortaliza con variedad, superficie de 0.15m²,
agua inicial de 1L y cultivada en invernadero.
"""

from python_forestacion.entidades.cultivos.hortaliza import Hortaliza
from python_forestacion.constantes import (
    AGUA_INICIAL_LECHUGA,
    SUPERFICIE_LECHUGA
)


class Lechuga(Hortaliza):
    """
    Entidad que representa un cultivo de Lechuga.

    La lechuga es una hortaliza de ciclo corto cultivada en invernadero.

    Attributes:
        _variedad: Variedad de la lechuga (ej: Criolla, Romana, Iceberg).
    """

    def __init__(self, variedad: str):
        """
        Inicializa una Lechuga con su variedad.

        Args:
            variedad: Nombre de la variedad de lechuga.
        """
        super().__init__(
            agua=AGUA_INICIAL_LECHUGA,
            superficie=SUPERFICIE_LECHUGA,
            invernadero=True
        )
        self._variedad = variedad

    def get_variedad(self) -> str:
        """
        Obtiene la variedad de la lechuga.

        Returns:
            Nombre de la variedad.
        """
        return self._variedad

    def set_variedad(self, variedad: str) -> None:
        """
        Establece la variedad de la lechuga.

        Args:
            variedad: Nueva variedad de lechuga.
        """
        self._variedad = variedad
        