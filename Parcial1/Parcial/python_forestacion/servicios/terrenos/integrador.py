"""
Archivo integrador generado automaticamente
Directorio: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/servicios/terrenos
Fecha: 2025-10-28 22:33:55
Total de archivos integrados: 4
"""

# ================================================================================
# ARCHIVO 1/4: __init__.py
# Ruta: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/servicios/terrenos/__init__.py
# ================================================================================

"""Paquete de servicios de terrenos."""

from python_forestacion.servicios.terrenos.tierra_service import TierraService
from python_forestacion.servicios.terrenos.plantacion_service import PlantacionService
from python_forestacion.servicios.terrenos.registro_forestal_service import (
    RegistroForestalService
)

__all__ = [
    "TierraService",
    "PlantacionService",
    "RegistroForestalService",
]

# ================================================================================
# ARCHIVO 2/4: plantacion_service.py
# Ruta: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/servicios/terrenos/plantacion_service.py
# ================================================================================

"""
Servicio para operaciones con Plantacion.

Segun US-002, US-008 y US-TECH-002: PlantacionService usa CultivoFactory
para plantar cultivos, valida superficie disponible y gestiona riego.
"""

from datetime import date
from typing import TYPE_CHECKING

from python_forestacion.patrones.factory.cultivo_factory import CultivoFactory
from python_forestacion.excepciones.superficie_insuficiente_exception import (
    SuperficieInsuficienteException
)
from python_forestacion.excepciones.agua_agotada_exception import (
    AguaAgotadaException
)
from python_forestacion.constantes import AGUA_MINIMA

if TYPE_CHECKING:
    from python_forestacion.entidades.terrenos.plantacion import Plantacion
    from python_forestacion.entidades.cultivos.cultivo import Cultivo


class PlantacionService:
    """
    Servicio para operaciones con plantaciones.

    Este servicio es responsable de plantar cultivos usando Factory Method,
    regar cultivos, validar superficie y gestionar el agua disponible.

    Segun US-TECH-002: El metodo plantar() usa CultivoFactory internamente,
    por lo que el cliente NO conoce las clases concretas de cultivos.
    """

    def plantar(
        self,
        plantacion: 'Plantacion',
        especie: str,
        cantidad: int
    ) -> None:
        """
        Planta cultivos en la plantacion usando Factory Method.

        Este metodo usa CultivoFactory para crear cultivos sin que el cliente
        conozca las clases concretas. Valida que haya suficiente superficie
        disponible antes de plantar.

        Args:
            plantacion: Plantacion donde plantar.
            especie: Nombre de la especie (Pino, Olivo, Lechuga, Zanahoria).
            cantidad: Cantidad de cultivos a plantar.

        Raises:
            SuperficieInsuficienteException: Si no hay suficiente superficie.
            ValueError: Si especie es desconocida (lanzada por Factory).
            ValueError: Si cantidad es menor o igual a 0.
        """
        if cantidad <= 0:
            raise ValueError("La cantidad debe ser mayor a 0")

        # Crear UN cultivo usando Factory para obtener la superficie
        cultivo_temporal = CultivoFactory.crear_cultivo(especie)
        superficie_por_cultivo = cultivo_temporal.get_superficie()

        # Calcular superficie total requerida
        superficie_requerida = superficie_por_cultivo * cantidad

        # Validar superficie disponible
        superficie_disponible = plantacion.get_superficie_disponible()
        if superficie_requerida > superficie_disponible:
            raise SuperficieInsuficienteException(
                superficie_requerida=superficie_requerida,
                superficie_disponible=superficie_disponible
            )

        # Plantar cultivos usando Factory Method
        for _ in range(cantidad):
            # Cada cultivo se crea via Factory (patron Factory Method)
            cultivo = CultivoFactory.crear_cultivo(especie)
            plantacion.agregar_cultivo(cultivo)

        print(f"[INFO] Se plantaron {cantidad} {especie}(s) exitosamente")

    def regar(
        self,
        plantacion: 'Plantacion',
        fecha: date,
        temperatura: float,
        humedad: float
    ) -> None:
        """
        Riega todos los cultivos de la plantacion.

        Calcula el agua total necesaria, valida disponibilidad y
        riega todos los cultivos. Usa el registry para absorcion.

        Args:
            plantacion: Plantacion a regar.
            fecha: Fecha actual para calculo seasonal.
            temperatura: Temperatura ambiente en grados Celsius.
            humedad: Humedad ambiente en porcentaje.

        Raises:
            AguaAgotadaException: Si no hay suficiente agua disponible.
        """
        from python_forestacion.servicios.cultivos.cultivo_service_registry import (
            CultivoServiceRegistry
        )

        cultivos = plantacion.get_cultivos()
        if not cultivos:
            print("[INFO] No hay cultivos para regar")
            return

        # Obtener instancia unica del registry (Singleton)
        registry = CultivoServiceRegistry.get_instance()

        # Calcular agua total necesaria
        agua_total_necesaria = 0
        for cultivo in cultivos:
            # El registry determina cuanto agua absorbe cada cultivo
            agua_cultivo = registry.calcular_absorcion_previa(
                cultivo=cultivo,
                fecha=fecha,
                temperatura=temperatura,
                humedad=humedad
            )
            agua_total_necesaria += agua_cultivo

        # Validar agua disponible
        agua_disponible = plantacion.get_agua_disponible()
        if agua_disponible < agua_total_necesaria:
            raise AguaAgotadaException(
                agua_disponible=agua_disponible,
                agua_requerida=agua_total_necesaria
            )

        # Regar cultivos
        agua_consumida = 0
        for cultivo in cultivos:
            agua_absorbida = registry.absorber_agua(
                cultivo=cultivo,
                fecha=fecha,
                temperatura=temperatura,
                humedad=humedad
            )
            agua_consumida += agua_absorbida

        # Actualizar agua disponible
        plantacion.set_agua_disponible(agua_disponible - agua_consumida)

        print(f"[INFO] Riego completado. Agua consumida: {agua_consumida}L")
        print(f"[INFO] Agua restante: {plantacion.get_agua_disponible()}L")

    def validar_agua_suficiente(self, plantacion: 'Plantacion') -> bool:
        """
        Valida si hay suficiente agua para operaciones.

        Args:
            plantacion: Plantacion a validar.

        Returns:
            True si hay suficiente agua, False en caso contrario.
        """
        return plantacion.get_agua_disponible() >= AGUA_MINIMA

    def mostrar_estado(self, plantacion: 'Plantacion') -> None:
        """
        Muestra el estado actual de la plantacion.

        Args:
            plantacion: Plantacion a mostrar.
        """
        print(f"\n[PLANTACION: {plantacion.get_nombre()}]")
        print(f"  Superficie Total: {plantacion.get_superficie()}m²")
        print(f"  Superficie Ocupada: {plantacion.get_superficie_ocupada():.2f}m²")
        print(f"  Superficie Disponible: {plantacion.get_superficie_disponible():.2f}m²")
        print(f"  Agua Disponible: {plantacion.get_agua_disponible()}L")
        print(f"  Cultivos Plantados: {len(plantacion.get_cultivos())}")
        print(f"  Trabajadores Asignados: {len(plantacion.get_trabajadores())}")

# ================================================================================
# ARCHIVO 3/4: registro_forestal_service.py
# Ruta: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/servicios/terrenos/registro_forestal_service.py
# ================================================================================

"""
Servicio para operaciones con RegistroForestal.

Segun US-003 y US-021 a US-023: Permite crear, persistir y recuperar
registros forestales usando serializacion con Pickle.
"""

import pickle
import os
from typing import TYPE_CHECKING, Optional

from python_forestacion.excepciones.persistencia_exception import (
    PersistenciaException
)
from python_forestacion.constantes import (
    DIRECTORIO_DATOS,
    EXTENSION_ARCHIVO_DATOS
)

if TYPE_CHECKING:
    from python_forestacion.entidades.terrenos.registro_forestal import (
        RegistroForestal
    )
    from python_forestacion.entidades.terrenos.tierra import Tierra
    from python_forestacion.entidades.terrenos.plantacion import Plantacion


class RegistroForestalService:
    """
    Servicio para operaciones con registros forestales.

    Proporciona funcionalidad para crear, persistir y recuperar registros
    forestales usando serializacion con Pickle.
    """

    def crear_registro(
        self,
        id_padron: int,
        tierra: 'Tierra',
        plantacion: 'Plantacion',
        propietario: str,
        avaluo: float
    ) -> 'RegistroForestal':
        """
        Crea un registro forestal completo.

        Args:
            id_padron: Numero de padron unico.
            tierra: Terreno asociado.
            plantacion: Plantacion asociada.
            propietario: Nombre del propietario.
            avaluo: Avaluo fiscal.

        Returns:
            RegistroForestal creado.

        Raises:
            ValueError: Si avaluo es negativo.
            ValueError: Si id_padron es negativo.
        """
        from python_forestacion.entidades.terrenos.registro_forestal import (
            RegistroForestal
        )

        return RegistroForestal(
            id_padron=id_padron,
            tierra=tierra,
            plantacion=plantacion,
            propietario=propietario,
            avaluo=avaluo
        )

    def guardar(
        self,
        registro: 'RegistroForestal',
        directorio: str = DIRECTORIO_DATOS
    ) -> str:
        """
        Persiste un registro forestal en disco usando Pickle.

        Segun US-021: El archivo se guarda como {propietario}.dat en el
        directorio especificado.

        Args:
            registro: Registro a persistir.
            directorio: Directorio donde guardar (default: data/).

        Returns:
            Ruta completa del archivo guardado.

        Raises:
            PersistenciaException: Si ocurre un error al guardar.
        """
        try:
            # Crear directorio si no existe
            os.makedirs(directorio, exist_ok=True)

            # Generar nombre de archivo: {propietario}.dat
            propietario = registro.get_propietario()
            nombre_archivo = f"{propietario}{EXTENSION_ARCHIVO_DATOS}"
            ruta_completa = os.path.join(directorio, nombre_archivo)

            # Serializar con Pickle
            with open(ruta_completa, 'wb') as archivo:
                pickle.dump(registro, archivo)

            print(f"[INFO] Registro guardado exitosamente en: {ruta_completa}")
            return ruta_completa

        except Exception as e:
            raise PersistenciaException(
                archivo=ruta_completa if 'ruta_completa' in locals() else "desconocido",
                operacion="guardar",
                detalle=str(e)
            )

    def cargar(
        self,
        propietario: str,
        directorio: str = DIRECTORIO_DATOS
    ) -> Optional['RegistroForestal']:
        """
        Recupera un registro forestal desde disco.

        Segun US-022: Lee el archivo {propietario}.dat y deserializa el registro.

        Args:
            propietario: Nombre del propietario del registro.
            directorio: Directorio donde buscar (default: data/).

        Returns:
            RegistroForestal recuperado o None si no existe.

        Raises:
            PersistenciaException: Si ocurre un error al cargar.
        """
        nombre_archivo = f"{propietario}{EXTENSION_ARCHIVO_DATOS}"
        ruta_completa = os.path.join(directorio, nombre_archivo)

        try:
            # Verificar si archivo existe
            if not os.path.exists(ruta_completa):
                print(f"[INFO] No se encontro registro para: {propietario}")
                return None

            # Deserializar con Pickle
            with open(ruta_completa, 'rb') as archivo:
                registro = pickle.load(archivo)

            print(f"[INFO] Registro cargado exitosamente desde: {ruta_completa}")
            return registro

        except Exception as e:
            raise PersistenciaException(
                archivo=ruta_completa,
                operacion="cargar",
                detalle=str(e)
            )

    def existe_registro(
        self,
        propietario: str,
        directorio: str = DIRECTORIO_DATOS
    ) -> bool:
        """
        Verifica si existe un registro guardado para un propietario.

        Args:
            propietario: Nombre del propietario.
            directorio: Directorio donde buscar (default: data/).

        Returns:
            True si existe el archivo, False en caso contrario.
        """
        nombre_archivo = f"{propietario}{EXTENSION_ARCHIVO_DATOS}"
        ruta_completa = os.path.join(directorio, nombre_archivo)
        return os.path.exists(ruta_completa)

# ================================================================================
# ARCHIVO 4/4: tierra_service.py
# Ruta: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/servicios/terrenos/tierra_service.py
# ================================================================================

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

