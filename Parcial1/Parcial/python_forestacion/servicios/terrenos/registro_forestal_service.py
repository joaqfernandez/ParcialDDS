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