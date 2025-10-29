"""
Entidad Pino - Arbol de madera con variedad configurable.

Segun US-004: Pino es un arbol con variedad (Parana, Elliott, Taeda),
superficie de 2.0m², agua inicial de 2L y altura inicial de 1.0m.
"""

from python_forestacion.entidades.cultivos.arbol import Arbol
from python_forestacion.constantes import (
    AGUA_INICIAL_PINO,
    SUPERFICIE_PINO,
    ALTURA_INICIAL_PINO
)


class Pino(Arbol):
    """
    Entidad que representa un cultivo de Pino.

    El pino es un arbol maderable con diferentes variedades disponibles
    (Parana, Elliott, Taeda, etc.).

    Attributes:
        _variedad: Variedad del pino (ej: Parana, Elliott, Taeda).
    """

    def __init__(self, variedad: str):
        """
        Inicializa un Pino con su variedad.

        Args:
            variedad: Nombre de la variedad del pino.
        """
        super().__init__(
            agua=AGUA_INICIAL_PINO,
            superficie=SUPERFICIE_PINO,
            altura=ALTURA_INICIAL_PINO
        )
        self._variedad = variedad

    def get_variedad(self) -> str:
        """
        Obtiene la variedad del pino.

        Returns:
            Nombre de la variedad.
        """
        return self._variedad

    def set_variedad(self, variedad: str) -> None:
        """
        Establece la variedad del pino.

        Args:
            variedad: Nueva variedad del pino.
        """
        self._variedad = variedad