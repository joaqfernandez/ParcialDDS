"""
Clase base para cultivos de tipo hortaliza.

Las hortalizas son cultivos de ciclo corto que pueden cultivarse en invernadero.
"""

from python_forestacion.entidades.cultivos.cultivo import Cultivo


class Hortaliza(Cultivo):
    """
    Clase base para hortalizas (Lechuga, Zanahoria).

    Las hortalizas se caracterizan por ser cultivos de ciclo corto y
    pueden requerir condiciones de invernadero.

    Attributes:
        _invernadero: Indica si la hortaliza esta en invernadero.
    """

    def __init__(self, agua: int, superficie: float, invernadero: bool):
        """
        Inicializa una hortaliza con agua, superficie e invernadero.

        Args:
            agua: Litros de agua iniciales.
            superficie: Metros cuadrados que ocupa.
            invernadero: True si esta en invernadero, False en caso contrario.
        """
        super().__init__(agua, superficie)
        self._invernadero = invernadero

    def get_invernadero(self) -> bool:
        """
        Obtiene si la hortaliza esta en invernadero.

        Returns:
            True si esta en invernadero, False en caso contrario.
        """
        return self._invernadero

    def set_invernadero(self, invernadero: bool) -> None:
        """
        Establece si la hortaliza esta en invernadero.

        Args:
            invernadero: True para invernadero, False para exterior.
        """
        self._invernadero = invernadero