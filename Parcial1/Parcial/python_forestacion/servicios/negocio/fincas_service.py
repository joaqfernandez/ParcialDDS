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