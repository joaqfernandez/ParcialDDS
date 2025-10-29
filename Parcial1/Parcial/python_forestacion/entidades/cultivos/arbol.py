"""
Clase base para cultivos de tipo arbol.

Los arboles tienen caracteristicas especificas como altura y crecimiento
a lo largo del tiempo.
"""

from python_forestacion.entidades.cultivos.cultivo import Cultivo


class Arbol(Cultivo):
    """
    Clase base para arboles (Pino, Olivo).

    Los arboles se caracterizan por tener altura y capacidad de crecimiento.

    Attributes:
        _altura: Altura del arbol en metros.
    """

    def __init__(self, agua: int, superficie: float, altura: float):
        """
        Inicializa un arbol con agua, superficie y altura.

        Args:
            agua: Litros de agua iniciales.
            superficie: Metros cuadrados que ocupa.
            altura: Altura inicial en metros.

        Raises:
            ValueError: Si altura es negativa o cero.
        """
        super().__init__(agua, superficie)
        if altura <= 0:
            raise ValueError("La altura debe ser mayor a 0")
        self._altura = altura

    def get_altura(self) -> float:
        """
        Obtiene la altura del arbol.

        Returns:
            Altura en metros.
        """
        return self._altura

    def set_altura(self, altura: float) -> None:
        """
        Establece la altura del arbol.

        Args:
            altura: Nueva altura en metros.

        Raises:
            ValueError: Si altura es negativa o cero.
        """
        if altura <= 0:
            raise ValueError("La altura debe ser mayor a 0")
        self._altura = altura