"""
Enumeracion de tipos de aceituna disponibles para olivos.

Segun US-005: Los tipos disponibles son Arbequina, Picual y Manzanilla.
"""

from enum import Enum


class TipoAceituna(Enum):
    """
    Tipos de aceituna que pueden producir los olivos.

    Attributes:
        ARBEQUINA: Variedad de aceituna Arbequina.
        PICUAL: Variedad de aceituna Picual.
        MANZANILLA: Variedad de aceituna Manzanilla.
    """

    ARBEQUINA = "Arbequina"
    PICUAL = "Picual"
    MANZANILLA = "Manzanilla"