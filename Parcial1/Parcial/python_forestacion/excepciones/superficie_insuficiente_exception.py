"""
Excepcion para casos de superficie insuficiente en plantaciones.

Se lanza cuando se intenta plantar cultivos pero no hay suficiente superficie
disponible en la plantacion.
"""

from python_forestacion.excepciones.forestacion_exception import ForestacionException


class SuperficieInsuficienteException(ForestacionException):
    """
    Excepcion lanzada cuando no hay suficiente superficie para plantar.

    Esta excepcion se utiliza cuando la superficie requerida para plantar
    cultivos excede la superficie disponible en la plantacion.

    Attributes:
        _superficie_requerida: Superficie total necesaria en metros cuadrados.
        _superficie_disponible: Superficie disponible en la plantacion.
    """

    def __init__(
        self,
        superficie_requerida: float,
        superficie_disponible: float
    ):
        """
        Inicializa la excepcion con datos de superficie.

        Args:
            superficie_requerida: Metros cuadrados necesarios para plantar.
            superficie_disponible: Metros cuadrados disponibles en plantacion.
        """
        user_message = (
            f"No hay suficiente superficie disponible para plantar. "
            f"Se requieren {superficie_requerida:.2f}m² pero solo hay "
            f"{superficie_disponible:.2f}m² disponibles."
        )
        technical_message = (
            f"SuperficieInsuficienteException: "
            f"Requerida={superficie_requerida}, "
            f"Disponible={superficie_disponible}, "
            f"Deficit={superficie_requerida - superficie_disponible}"
        )
        super().__init__(user_message, technical_message)
        self._superficie_requerida = superficie_requerida
        self._superficie_disponible = superficie_disponible

    def get_superficie_requerida(self) -> float:
        """
        Obtiene la superficie requerida.

        Returns:
            Superficie necesaria en metros cuadrados.
        """
        return self._superficie_requerida

    def get_superficie_disponible(self) -> float:
        """
        Obtiene la superficie disponible.

        Returns:
            Superficie disponible en metros cuadrados.
        """
        return self._superficie_disponible

    def get_deficit_superficie(self) -> float:
        """
        Calcula el deficit de superficie.

        Returns:
            Diferencia entre superficie requerida y disponible.
        """
        return self._superficie_requerida - self._superficie_disponible