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