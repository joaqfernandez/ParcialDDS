"""
Clase base abstracta para todos los cultivos del sistema.

Define la estructura comun que comparten todos los tipos de cultivos
(arboles y hortalizas).
"""

from abc import ABC


class Cultivo(ABC):
    """
    Clase base abstracta para cultivos.

    Esta clase define los atributos comunes a todos los cultivos del sistema,
    incluyendo arboles (Pino, Olivo) y hortalizas (Lechuga, Zanahoria).

    Attributes:
        _agua: Cantidad de agua en litros disponible en el cultivo.
        _superficie: Superficie en metros cuadrados que ocupa el cultivo.
    """

    def __init__(self, agua: int, superficie: float):
        """
        Inicializa un cultivo con agua y superficie.

        Args:
            agua: Litros de agua iniciales del cultivo.
            superficie: Metros cuadrados que ocupa el cultivo.

        Raises:
            ValueError: Si superficie es menor o igual a 0.
            ValueError: Si agua es negativa.
        """
        if superficie <= 0:
            raise ValueError("La superficie debe ser mayor a 0")
        if agua < 0:
            raise ValueError("El agua no puede ser negativa")

        self._agua = agua
        self._superficie = superficie

    def get_agua(self) -> int:
        """
        Obtiene la cantidad de agua del cultivo.

        Returns:
            Litros de agua disponibles.
        """
        return self._agua

    def set_agua(self, agua: int) -> None:
        """
        Establece la cantidad de agua del cultivo.

        Args:
            agua: Nueva cantidad de agua en litros.

        Raises:
            ValueError: Si agua es negativa.
        """
        if agua < 0:
            raise ValueError("El agua no puede ser negativa")
        self._agua = agua

    def get_superficie(self) -> float:
        """
        Obtiene la superficie que ocupa el cultivo.

        Returns:
            Superficie en metros cuadrados.
        """
        return self._superficie

    def set_superficie(self, superficie: float) -> None:
        """
        Establece la superficie del cultivo.

        Args:
            superficie: Nueva superficie en metros cuadrados.

        Raises:
            ValueError: Si superficie es menor o igual a 0.
        """
        if superficie <= 0:
            raise ValueError("La superficie debe ser mayor a 0")
        self._superficie = superficie