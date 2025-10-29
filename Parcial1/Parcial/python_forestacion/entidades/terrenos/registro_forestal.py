"""
Entidad RegistroForestal - Vincula terreno, plantacion y datos legales.

Segun US-003: RegistroForestal contiene padron, tierra, plantacion,
propietario y avaluo fiscal.
"""

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from python_forestacion.entidades.terrenos.tierra import Tierra
    from python_forestacion.entidades.terrenos.plantacion import Plantacion


class RegistroForestal:
    """
    Entidad que representa un registro forestal oficial completo.

    El registro forestal vincula un terreno con su plantacion, propietario
    y avaluo fiscal para documentacion oficial y auditoria.

    Attributes:
        _id_padron: Numero de padron unico.
        _tierra: Referencia al terreno.
        _plantacion: Referencia a la plantacion.
        _propietario: Nombre del propietario.
        _avaluo: Avaluo fiscal en moneda local.
    """

    def __init__(
        self,
        id_padron: int,
        tierra: 'Tierra',
        plantacion: 'Plantacion',
        propietario: str,
        avaluo: float
    ):
        """
        Inicializa un RegistroForestal con todos sus datos.

        Args:
            id_padron: Numero de padron unico.
            tierra: Terreno asociado.
            plantacion: Plantacion asociada.
            propietario: Nombre del propietario.
            avaluo: Avaluo fiscal (numero decimal positivo).

        Raises:
            ValueError: Si avaluo es negativo.
            ValueError: Si id_padron es negativo.
        """
        if avaluo < 0:
            raise ValueError("El avaluo no puede ser negativo")
        if id_padron < 0:
            raise ValueError("El padron debe ser un numero positivo")

        self._id_padron = id_padron
        self._tierra = tierra
        self._plantacion = plantacion
        self._propietario = propietario
        self._avaluo = avaluo

    def get_id_padron(self) -> int:
        """
        Obtiene el numero de padron.

        Returns:
            Numero de padron.
        """
        return self._id_padron

    def set_id_padron(self, id_padron: int) -> None:
        """
        Establece el numero de padron.

        Args:
            id_padron: Nuevo numero de padron.

        Raises:
            ValueError: Si id_padron es negativo.
        """
        if id_padron < 0:
            raise ValueError("El padron debe ser un numero positivo")
        self._id_padron = id_padron

    def get_tierra(self) -> 'Tierra':
        """
        Obtiene el terreno asociado.

        Returns:
            Terreno del registro.
        """
        return self._tierra

    def set_tierra(self, tierra: 'Tierra') -> None:
        """
        Establece el terreno asociado.

        Args:
            tierra: Nuevo terreno.
        """
        self._tierra = tierra

    def get_plantacion(self) -> 'Plantacion':
        """
        Obtiene la plantacion asociada.

        Returns:
            Plantacion del registro.
        """
        return self._plantacion

    def set_plantacion(self, plantacion: 'Plantacion') -> None:
        """
        Establece la plantacion asociada.

        Args:
            plantacion: Nueva plantacion.
        """
        self._plantacion = plantacion

    def get_propietario(self) -> str:
        """
        Obtiene el nombre del propietario.

        Returns:
            Nombre del propietario.
        """
        return self._propietario

    def set_propietario(self, propietario: str) -> None:
        """
        Establece el nombre del propietario.

        Args:
            propietario: Nuevo nombre del propietario.
        """
        self._propietario = propietario

    def get_avaluo(self) -> float:
        """
        Obtiene el avaluo fiscal.

        Returns:
            Avaluo fiscal.
        """
        return self._avaluo

    def set_avaluo(self, avaluo: float) -> None:
        """
        Establece el avaluo fiscal.

        Args:
            avaluo: Nuevo avaluo fiscal.

        Raises:
            ValueError: Si avaluo es negativo.
        """
        if avaluo < 0:
            raise ValueError("El avaluo no puede ser negativo")
        self._avaluo = avaluo

    def mostrar_registro(self) -> None:
        """
        Muestra el registro forestal completo en consola.

        Imprime todos los datos del registro en formato legible.
        """
        print("\nREGISTRO FORESTAL")
        print("=================")
        print(f"Padron:      {self._id_padron}")
        print(f"Propietario: {self._propietario}")
        print(f"Avaluo:      {self._avaluo}")
        print(f"Domicilio:   {self._tierra.get_domicilio()}")
        print(f"Superficie:  {self._tierra.get_superficie()}m²")
        print(f"Cantidad de cultivos plantados: {len(self._plantacion.get_cultivos())}")