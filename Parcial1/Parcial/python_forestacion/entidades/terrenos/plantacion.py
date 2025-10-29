"""
Entidad Plantacion - Organiza cultivos y trabajadores en un terreno.

Segun US-002: Plantacion tiene nombre, superficie, agua disponible,
lista de cultivos y lista de trabajadores.
"""

from typing import List, TYPE_CHECKING
from python_forestacion.constantes import AGUA_INICIAL_PLANTACION

if TYPE_CHECKING:
    from python_forestacion.entidades.cultivos.cultivo import Cultivo
    from python_forestacion.entidades.personal.trabajador import Trabajador


class Plantacion:
    """
    Entidad que representa una plantacion dentro de un terreno.

    La plantacion organiza los cultivos y trabajadores, controla la superficie
    ocupada vs disponible y gestiona el agua disponible para riego.

    Attributes:
        _nombre: Nombre identificatorio de la plantacion.
        _superficie: Superficie maxima disponible en metros cuadrados.
        _agua_disponible: Litros de agua disponibles para riego.
        _cultivos: Lista de cultivos plantados.
        _trabajadores: Lista de trabajadores asignados.
        _superficie_ocupada: Superficie actualmente ocupada por cultivos.
    """

    def __init__(
        self,
        nombre: str,
        superficie: float,
        agua: int = AGUA_INICIAL_PLANTACION
    ):
        """
        Inicializa una Plantacion con nombre, superficie y agua inicial.

        Args:
            nombre: Nombre identificatorio de la plantacion.
            superficie: Superficie maxima en metros cuadrados.
            agua: Agua inicial en litros (default: 500L).

        Raises:
            ValueError: Si superficie es menor o igual a 0.
            ValueError: Si agua es negativa.
        """
        if superficie <= 0:
            raise ValueError("La superficie debe ser mayor a cero")
        if agua < 0:
            raise ValueError("El agua no puede ser negativa")

        self._nombre = nombre
        self._superficie = superficie
        self._agua_disponible = agua
        self._cultivos: List['Cultivo'] = []
        self._trabajadores: List['Trabajador'] = []
        self._superficie_ocupada = 0.0

    def get_nombre(self) -> str:
        """
        Obtiene el nombre de la plantacion.

        Returns:
            Nombre de la plantacion.
        """
        return self._nombre

    def set_nombre(self, nombre: str) -> None:
        """
        Establece el nombre de la plantacion.

        Args:
            nombre: Nuevo nombre.
        """
        self._nombre = nombre

    def get_superficie(self) -> float:
        """
        Obtiene la superficie maxima de la plantacion.

        Returns:
            Superficie total en metros cuadrados.
        """
        return self._superficie

    def set_superficie(self, superficie: float) -> None:
        """
        Establece la superficie maxima de la plantacion.

        Args:
            superficie: Nueva superficie en metros cuadrados.

        Raises:
            ValueError: Si superficie es menor o igual a 0.
        """
        if superficie <= 0:
            raise ValueError("La superficie debe ser mayor a cero")
        self._superficie = superficie

    def get_agua_disponible(self) -> int:
        """
        Obtiene el agua disponible para riego.

        Returns:
            Litros de agua disponibles.
        """
        return self._agua_disponible

    def set_agua_disponible(self, agua: int) -> None:
        """
        Establece el agua disponible para riego.

        Args:
            agua: Nueva cantidad de agua en litros.

        Raises:
            ValueError: Si agua es negativa.
        """
        if agua < 0:
            raise ValueError("El agua no puede ser negativa")
        self._agua_disponible = agua

    def get_cultivos(self) -> List['Cultivo']:
        """
        Obtiene la lista de cultivos plantados.

        Returns:
            Lista de cultivos.
        """
        return self._cultivos

    def agregar_cultivo(self, cultivo: 'Cultivo') -> None:
        """
        Agrega un cultivo a la plantacion.

        Args:
            cultivo: Cultivo a agregar.
        """
        self._cultivos.append(cultivo)
        self._superficie_ocupada += cultivo.get_superficie()

    def get_trabajadores(self) -> List['Trabajador']:
        """
        Obtiene la lista de trabajadores asignados.

        Returns:
            Lista de trabajadores.
        """
        return self._trabajadores

    def agregar_trabajador(self, trabajador: 'Trabajador') -> None:
        """
        Agrega un trabajador a la plantacion.

        Args:
            trabajador: Trabajador a asignar.
        """
        if trabajador not in self._trabajadores:
            self._trabajadores.append(trabajador)

    def get_superficie_ocupada(self) -> float:
        """
        Obtiene la superficie actualmente ocupada por cultivos.

        Returns:
            Superficie ocupada en metros cuadrados.
        """
        return self._superficie_ocupada

    def get_superficie_disponible(self) -> float:
        """
        Calcula la superficie disponible para plantar.

        Returns:
            Superficie disponible (total - ocupada) en metros cuadrados.
        """
        return self._superficie - self._superficie_ocupada

    def incrementar_superficie_ocupada(self, cantidad: float) -> None:
        """
        Incrementa la superficie ocupada.

        Args:
            cantidad: Cantidad de superficie a incrementar.
        """
        self._superficie_ocupada += cantidad

    def decrementar_superficie_ocupada(self, cantidad: float) -> None:
        """
        Decrementa la superficie ocupada.

        Args:
            cantidad: Cantidad de superficie a decrementar.
        """
        self._superficie_ocupada -= cantidad
        if self._superficie_ocupada < 0:
            self._superficie_ocupada = 0.0