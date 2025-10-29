"""
Archivo integrador generado automaticamente
Directorio: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/entidades/terrenos
Fecha: 2025-10-28 22:33:55
Total de archivos integrados: 4
"""

# ================================================================================
# ARCHIVO 1/4: __init__.py
# Ruta: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/entidades/terrenos/__init__.py
# ================================================================================

"""Paquete de entidades de terrenos."""

from python_forestacion.entidades.terrenos.tierra import Tierra
from python_forestacion.entidades.terrenos.plantacion import Plantacion
from python_forestacion.entidades.terrenos.registro_forestal import RegistroForestal

__all__ = [
    "Tierra",
    "Plantacion",
    "RegistroForestal",
]

# ================================================================================
# ARCHIVO 2/4: plantacion.py
# Ruta: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/entidades/terrenos/plantacion.py
# ================================================================================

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

# ================================================================================
# ARCHIVO 3/4: registro_forestal.py
# Ruta: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/entidades/terrenos/registro_forestal.py
# ================================================================================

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

# ================================================================================
# ARCHIVO 4/4: tierra.py
# Ruta: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/entidades/terrenos/tierra.py
# ================================================================================

"""
Entidad Tierra - Representa un terreno forestal con registro catastral.

Segun US-001: Tierra tiene padron catastral, superficie y domicilio.
"""

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from python_forestacion.entidades.terrenos.plantacion import Plantacion


class Tierra:
    """
    Entidad que representa un terreno forestal registrado.

    La tierra tiene un padron catastral unico, superficie en metros cuadrados
    y domicilio de ubicacion. Puede tener una plantacion asociada.

    Attributes:
        _id_padron_catastral: Numero de padron catastral unico.
        _superficie: Superficie del terreno en metros cuadrados.
        _domicilio: Domicilio de ubicacion del terreno.
        _finca: Plantacion asociada al terreno (opcional).
    """

    def __init__(
        self,
        id_padron_catastral: int,
        superficie: float,
        domicilio: str
    ):
        """
        Inicializa una Tierra con sus datos catastrales.

        Args:
            id_padron_catastral: Numero de padron catastral (entero positivo).
            superficie: Superficie en metros cuadrados (debe ser mayor a 0).
            domicilio: Domicilio de ubicacion del terreno.

        Raises:
            ValueError: Si superficie es menor o igual a 0.
            ValueError: Si id_padron_catastral es negativo.
        """
        if superficie <= 0:
            raise ValueError("La superficie debe ser mayor a cero")
        if id_padron_catastral < 0:
            raise ValueError("El padron catastral debe ser un numero positivo")

        self._id_padron_catastral = id_padron_catastral
        self._superficie = superficie
        self._domicilio = domicilio
        self._finca = None

    def get_id_padron_catastral(self) -> int:
        """
        Obtiene el numero de padron catastral.

        Returns:
            Numero de padron catastral.
        """
        return self._id_padron_catastral

    def set_id_padron_catastral(self, id_padron_catastral: int) -> None:
        """
        Establece el numero de padron catastral.

        Args:
            id_padron_catastral: Nuevo numero de padron.

        Raises:
            ValueError: Si id_padron_catastral es negativo.
        """
        if id_padron_catastral < 0:
            raise ValueError("El padron catastral debe ser un numero positivo")
        self._id_padron_catastral = id_padron_catastral

    def get_superficie(self) -> float:
        """
        Obtiene la superficie del terreno.

        Returns:
            Superficie en metros cuadrados.
        """
        return self._superficie

    def set_superficie(self, superficie: float) -> None:
        """
        Establece la superficie del terreno.

        Args:
            superficie: Nueva superficie en metros cuadrados.

        Raises:
            ValueError: Si superficie es menor o igual a 0.
        """
        if superficie <= 0:
            raise ValueError("La superficie debe ser mayor a cero")
        self._superficie = superficie

    def get_domicilio(self) -> str:
        """
        Obtiene el domicilio del terreno.

        Returns:
            Domicilio de ubicacion.
        """
        return self._domicilio

    def set_domicilio(self, domicilio: str) -> None:
        """
        Establece el domicilio del terreno.

        Args:
            domicilio: Nuevo domicilio.
        """
        self._domicilio = domicilio

    def get_finca(self) -> 'Plantacion':
        """
        Obtiene la plantacion asociada al terreno.

        Returns:
            Plantacion asociada o None si no tiene.
        """
        return self._finca

    def set_finca(self, finca: 'Plantacion') -> None:
        """
        Establece la plantacion asociada al terreno.

        Args:
            finca: Plantacion a asociar.
        """
        self._finca = finca

