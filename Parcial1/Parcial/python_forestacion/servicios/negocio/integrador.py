"""
Archivo integrador generado automaticamente
Directorio: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/servicios/negocio
Fecha: 2025-10-28 22:33:55
Total de archivos integrados: 3
"""

# ================================================================================
# ARCHIVO 1/3: __init__.py
# Ruta: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/servicios/negocio/__init__.py
# ================================================================================

"""Paquete de servicios de negocio de alto nivel."""

from python_forestacion.servicios.negocio.paquete import Paquete
from python_forestacion.servicios.negocio.fincas_service import FincasService

__all__ = [
    "Paquete",
    "FincasService",
]

# ================================================================================
# ARCHIVO 2/3: fincas_service.py
# Ruta: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/servicios/negocio/fincas_service.py
# ================================================================================

"""
Servicio de alto nivel para operaciones de fincas.

Segun US-018 a US-020: Proporciona operaciones de negocio complejas
como cosecha tipada y fumigacion.
"""

from typing import Type, TypeVar, List, TYPE_CHECKING
from python_forestacion.servicios.negocio.paquete import Paquete

if TYPE_CHECKING:
    from python_forestacion.entidades.terrenos.plantacion import Plantacion
    from python_forestacion.entidades.cultivos.cultivo import Cultivo

T = TypeVar('T')


class FincasService:
    """
    Servicio de alto nivel para operaciones de fincas.

    Proporciona operaciones complejas que involucran multiples entidades
    y servicios, como cosecha tipada y fumigacion.
    """

    def cosechar_por_tipo(
        self,
        plantacion: 'Plantacion',
        tipo_cultivo: Type[T]
    ) -> Paquete[T]:
        """
        Cosecha cultivos de un tipo especifico en un paquete tipado.

        Segun US-019: Permite cosechar selectivamente por tipo de cultivo
        usando Generics para tipo-seguridad.

        Args:
            plantacion: Plantacion de donde cosechar.
            tipo_cultivo: Clase del tipo de cultivo a cosechar (ej: Pino).

        Returns:
            Paquete[T] con cultivos cosechados del tipo especificado.

        Examples:
            >>> from python_forestacion.entidades.cultivos.pino import Pino
            >>> paquete = fincas_service.cosechar_por_tipo(plantacion, Pino)
            >>> print(f"Cosechados {paquete.obtener_cantidad()} pinos")
        """
        paquete = Paquete[T]()

        for cultivo in plantacion.get_cultivos():
            if isinstance(cultivo, tipo_cultivo):
                paquete.agregar(cultivo)

        return paquete

    def fumigar_plantacion(
        self,
        plantacion: 'Plantacion',
        plaguicida: str
    ) -> None:
        """
        Fumiga toda la plantacion con un plaguicida.

        Segun US-020: Aplica plaguicida a todos los cultivos de la plantacion.

        Args:
            plantacion: Plantacion a fumigar.
            plaguicida: Nombre del plaguicida a aplicar.
        """
        cantidad_cultivos = len(plantacion.get_cultivos())

        if cantidad_cultivos == 0:
            print("[INFO] No hay cultivos para fumigar")
            return

        print(f"\n[FUMIGACION]")
        print(f"  Plaguicida: {plaguicida}")
        print(f"  Cultivos fumigados: {cantidad_cultivos}")
        print(f"  Plantacion: {plantacion.get_nombre()}")

    def mostrar_contenido_paquete(
        self,
        paquete: Paquete['Cultivo'],
        nombre_tipo: str
    ) -> None:
        """
        Muestra el contenido de un paquete de cultivos.

        Args:
            paquete: Paquete con cultivos.
            nombre_tipo: Nombre del tipo de cultivo (para display).
        """
        print(f"\n[PAQUETE DE {nombre_tipo.upper()}]")
        print(f"  Cantidad: {paquete.obtener_cantidad()}")

        if not paquete.esta_vacio():
            from python_forestacion.servicios.cultivos.cultivo_service_registry import (
                CultivoServiceRegistry
            )
            registry = CultivoServiceRegistry.get_instance()

            print(f"  Contenido:")
            for i, cultivo in enumerate(paquete.obtener_items(), 1):
                print(f"\n  {nombre_tipo} #{i}:")
                registry.mostrar_datos(cultivo)

# ================================================================================
# ARCHIVO 3/3: paquete.py
# Ruta: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/servicios/negocio/paquete.py
# ================================================================================

"""
Clase generica Paquete para empaquetado tipado de cultivos.

Segun US-019: Permite cosechar y empaquetar cultivos de forma tipo-segura
usando Generics.
"""

from typing import TypeVar, Generic, List

T = TypeVar('T')


class Paquete(Generic[T]):
    """
    Contenedor generico para empaquetar items de un tipo especifico.

    Usa Generics para garantizar tipo-seguridad en tiempo de compilacion.
    Util para empaquetar cultivos cosechados del mismo tipo.

    Type Parameters:
        T: Tipo de items que contiene el paquete.

    Attributes:
        _items: Lista de items empaquetados.

    Examples:
        >>> paquete_pinos = Paquete[Pino]()
        >>> paquete_pinos.agregar(pino1)
        >>> paquete_pinos.agregar(pino2)
        >>> print(paquete_pinos.obtener_cantidad())
        2
    """

    def __init__(self):
        """
        Inicializa un paquete vacio.
        """
        self._items: List[T] = []

    def agregar(self, item: T) -> None:
        """
        Agrega un item al paquete.

        Args:
            item: Item a agregar (tipo T).
        """
        self._items.append(item)

    def obtener_items(self) -> List[T]:
        """
        Obtiene todos los items del paquete.

        Returns:
            Lista de items empaquetados.
        """
        return self._items

    def obtener_cantidad(self) -> int:
        """
        Obtiene la cantidad de items en el paquete.

        Returns:
            Numero de items.
        """
        return len(self._items)

    def esta_vacio(self) -> bool:
        """
        Verifica si el paquete esta vacio.

        Returns:
            True si no tiene items, False en caso contrario.
        """
        return len(self._items) == 0

