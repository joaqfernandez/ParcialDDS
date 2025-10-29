"""
Servicio para operaciones con Tierra.

Segun US-001: Permite crear tierras con plantaciones asociadas
y gestionar los datos catastrales.
"""

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from python_forestacion.entidades.terrenos.tierra import Tierra
    from python_forestacion.entidades.terrenos.plantacion import Plantacion


class TierraService:
    """
    Servicio para operaciones con terrenos forestales.

    Proporciona funcionalidad para crear y gestionar tierras con sus
    plantaciones asociadas.
    """

    def crear_tierra_con_plantacion(
        self,
        id_padron_catastral: int,
        superficie: float,
        domicilio: str,
        nombre_plantacion: str
    ) -> 'Tierra':
        """
        Crea una tierra con su plantacion asociada.

        Args:
            id_padron_catastral: Numero de padron catastral.
            superficie: Superficie del terreno en metros cuadrados.
            domicilio: Domicilio de ubicacion.
            nombre_plantacion: Nombre de la plantacion a crear.

        Returns:
            Tierra creada con plantacion asociada.

        Raises:
            ValueError: Si superficie es menor o igual a 0.
            ValueError: Si id_padron_catastral es negativo.
        """
        from python_forestacion.entidades.terrenos.tierra import Tierra
        from python_forestacion.entidades.terrenos.plantacion import Plantacion

        # Crear tierra
        tierra = Tierra(
            id_padron_catastral=id_padron_catastral,
            superficie=superficie,
            domicilio=domicilio
        )

        # Crear plantacion asociada con la misma superficie
        plantacion = Plantacion(
            nombre=nombre_plantacion,
            superficie=superficie
        )

        # Asociar plantacion a tierra
        tierra.set_finca(plantacion)

        return tierra

    def crear_tierra(
        self,
        id_padron_catastral: int,
        superficie: float,
        domicilio: str
    ) -> 'Tierra':
        """
        Crea una tierra sin plantacion asociada.

        Args:
            id_padron_catastral: Numero de padron catastral.
            superficie: Superficie del terreno en metros cuadrados.
            domicilio: Domicilio de ubicacion.

        Returns:
            Tierra creada.

        Raises:
            ValueError: Si superficie es menor o igual a 0.
            ValueError: Si id_padron_catastral es negativo.
        """
        from python_forestacion.entidades.terrenos.tierra import Tierra

        return Tierra(
            id_padron_catastral=id_padron_catastral,
            superficie=superficie,
            domicilio=domicilio
        )

    def mostrar_datos(self, tierra: 'Tierra') -> None:
        """
        Muestra los datos de la tierra en consola.

        Args:
            tierra: Tierra a mostrar.
        """
        print(f"\n[TIERRA]")
        print(f"  Padron Catastral: {tierra.get_id_padron_catastral()}")
        print(f"  Superficie: {tierra.get_superficie()}m²")
        print(f"  Domicilio: {tierra.get_domicilio()}")
        if tierra.get_finca():
            print(f"  Plantacion: {tierra.get_finca().get_nombre()}")