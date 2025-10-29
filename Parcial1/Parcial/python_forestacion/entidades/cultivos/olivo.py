"""
Entidad Olivo - Arbol frutal con tipo de aceituna.

Segun US-005: Olivo es un arbol con tipo de aceituna (Arbequina, Picual, Manzanilla),
superficie de 3.0m², agua inicial de 5L y altura inicial de 0.5m.
"""

from python_forestacion.entidades.cultivos.arbol import Arbol
from python_forestacion.entidades.cultivos.tipo_aceituna import TipoAceituna
from python_forestacion.constantes import (
    AGUA_INICIAL_OLIVO,
    SUPERFICIE_OLIVO,
    ALTURA_INICIAL_OLIVO
)


class Olivo(Arbol):
    """
    Entidad que representa un cultivo de Olivo.

    El olivo es un arbol frutal que produce aceitunas de diferentes tipos.

    Attributes:
        _tipo_aceituna: Tipo de aceituna que produce el olivo.
    """

    def __init__(self, tipo_aceituna: TipoAceituna):
        """
        Inicializa un Olivo con su tipo de aceituna.

        Args:
            tipo_aceituna: Tipo de aceituna (enum TipoAceituna).
        """
        super().__init__(
            agua=AGUA_INICIAL_OLIVO,
            superficie=SUPERFICIE_OLIVO,
            altura=ALTURA_INICIAL_OLIVO
        )
        self._tipo_aceituna = tipo_aceituna

    def get_tipo_aceituna(self) -> TipoAceituna:
        """
        Obtiene el tipo de aceituna del olivo.

        Returns:
            Tipo de aceituna (enum).
        """
        return self._tipo_aceituna

    def set_tipo_aceituna(self, tipo_aceituna: TipoAceituna) -> None:
        """
        Establece el tipo de aceituna del olivo.

        Args:
            tipo_aceituna: Nuevo tipo de aceituna.
        """
        self._tipo_aceituna = tipo_aceituna