"""
Excepcion para casos de agua agotada en plantaciones.

Se lanza cuando se intenta regar cultivos pero no hay suficiente agua
disponible en la plantacion.
"""

from python_forestacion.excepciones.forestacion_exception import ForestacionException


class AguaAgotadaException(ForestacionException):
    """
    Excepcion lanzada cuando no hay suficiente agua para regar.

    Esta excepcion se utiliza cuando se intenta realizar operaciones de riego
    pero la cantidad de agua disponible es insuficiente.

    Attributes:
        _agua_disponible: Cantidad de agua disponible en litros.
        _agua_requerida: Cantidad de agua necesaria en litros.
    """

    def __init__(self, agua_disponible: int, agua_requerida: int = 0):
        """
        Inicializa la excepcion con datos de agua.

        Args:
            agua_disponible: Litros de agua disponibles en plantacion.
            agua_requerida: Litros de agua necesarios para la operacion.
        """
        if agua_requerida > 0:
            user_message = (
                f"Agua insuficiente para regar. "
                f"Se requieren {agua_requerida}L pero solo hay {agua_disponible}L disponibles."
            )
        else:
            user_message = (
                f"El agua de la plantacion esta agotada ({agua_disponible}L). "
                f"No se pueden realizar operaciones de riego."
            )

        technical_message = (
            f"AguaAgotadaException: "
            f"Disponible={agua_disponible}L, "
            f"Requerida={agua_requerida}L"
        )
        super().__init__(user_message, technical_message)
        self._agua_disponible = agua_disponible
        self._agua_requerida = agua_requerida

    def get_agua_disponible(self) -> int:
        """
        Obtiene la cantidad de agua disponible.

        Returns:
            Litros de agua disponibles.
        """
        return self._agua_disponible

    def get_agua_requerida(self) -> int:
        """
        Obtiene la cantidad de agua requerida.

        Returns:
            Litros de agua necesarios.
        """
        return self._agua_requerida