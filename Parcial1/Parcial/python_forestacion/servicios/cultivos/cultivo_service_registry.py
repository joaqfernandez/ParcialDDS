"""
Registry Singleton para dispatch polimorfico de servicios de cultivos.

Segun US-TECH-001 y US-TECH-005: Implementa Singleton thread-safe con
double-checked locking para garantizar una unica instancia compartida.
"""

import threading
from datetime import date
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from python_forestacion.entidades.cultivos.cultivo import Cultivo


class CultivoServiceRegistry:
    """
    Singleton Registry para dispatch polimorfico de servicios de cultivos.
    """

    _instance = None
    _lock = threading.Lock()

    def __new__(cls):
        """
        Controla la creacion de instancia unica (Singleton pattern).
        """
        if cls._instance is None:
            with cls._lock:
                if cls._instance is None:
                    cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self):
        """
        Inicializa el registry con servicios y handlers.
        """
        # Evitar reinicializacion
        if hasattr(self, '_inicializado') and self._inicializado:
            return

        # Imports locales
        from python_forestacion.servicios.cultivos.pino_service import PinoService
        from python_forestacion.servicios.cultivos.olivo_service import OlivoService
        from python_forestacion.servicios.cultivos.lechuga_service import LechugaService
        from python_forestacion.servicios.cultivos.zanahoria_service import (
            ZanahoriaService
        )
        from python_forestacion.entidades.cultivos.pino import Pino
        from python_forestacion.entidades.cultivos.olivo import Olivo
        from python_forestacion.entidades.cultivos.lechuga import Lechuga
        from python_forestacion.entidades.cultivos.zanahoria import Zanahoria

        # Crear servicios
        self._pino_service = PinoService()
        self._olivo_service = OlivoService()
        self._lechuga_service = LechugaService()
        self._zanahoria_service = ZanahoriaService()

        # Diccionario de handlers para absorber_agua
        self._absorber_agua_handlers = {
            Pino: self._absorber_agua_pino,
            Olivo: self._absorber_agua_olivo,
            Lechuga: self._absorber_agua_lechuga,
            Zanahoria: self._absorber_agua_zanahoria
        }

        # Diccionario de handlers para mostrar_datos
        self._mostrar_datos_handlers = {
            Pino: self._mostrar_datos_pino,
            Olivo: self._mostrar_datos_olivo,
            Lechuga: self._mostrar_datos_lechuga,
            Zanahoria: self._mostrar_datos_zanahoria
        }

        # Diccionario de handlers para crecer
        self._crecer_handlers = {
            Pino: self._crecer_pino,
            Olivo: self._crecer_olivo
        }

        self._inicializado = True

    @classmethod
    def get_instance(cls) -> 'CultivoServiceRegistry':
        """
        Obtiene la instancia unica del Singleton.
        """
        if cls._instance is None:
            cls._instance = cls()
        else:
            # Asegurar que esta inicializado
            cls._instance.__init__()
        return cls._instance

    def absorber_agua(
        self,
        cultivo: 'Cultivo',
        fecha: date,
        temperatura: float,
        humedad: float
    ) -> int:
        """
        Delega absorcion de agua al servicio apropiado.
        """
        tipo = type(cultivo)
        if tipo not in self._absorber_agua_handlers:
            raise ValueError(f"Tipo de cultivo no registrado: {tipo.__name__}")

        return self._absorber_agua_handlers[tipo](cultivo, fecha, temperatura, humedad)

    def calcular_absorcion_previa(
        self,
        cultivo: 'Cultivo',
        fecha: date,
        temperatura: float,
        humedad: float
    ) -> int:
        """
        Calcula cuanta agua absorberia un cultivo sin aplicarla.
        """
        tipo = type(cultivo)
        if tipo not in self._absorber_agua_handlers:
            raise ValueError(f"Tipo de cultivo no registrado: {tipo.__name__}")

        servicio = self._obtener_servicio_por_tipo(tipo)
        return servicio._estrategia_absorcion.calcular_absorcion(
            fecha=fecha,
            temperatura=temperatura,
            humedad=humedad,
            cultivo=cultivo
        )

    def mostrar_datos(self, cultivo: 'Cultivo') -> None:
        """
        Delega mostracion de datos al servicio apropiado.
        """
        tipo = type(cultivo)
        if tipo not in self._mostrar_datos_handlers:
            raise ValueError(f"Tipo de cultivo no registrado: {tipo.__name__}")

        self._mostrar_datos_handlers[tipo](cultivo)

    def crecer(self, cultivo: 'Cultivo') -> None:
        """
        Hace crecer un arbol si es aplicable.
        """
        tipo = type(cultivo)
        if tipo not in self._crecer_handlers:
            raise ValueError(f"El tipo {tipo.__name__} no puede crecer (no es arbol)")

        self._crecer_handlers[tipo](cultivo)

    # Handlers dedicados
    def _absorber_agua_pino(self, cultivo, fecha, temperatura, humedad) -> int:
        """Handler para absorcion de agua de Pino."""
        return self._pino_service.absorver_agua(cultivo, fecha, temperatura, humedad)

    def _absorber_agua_olivo(self, cultivo, fecha, temperatura, humedad) -> int:
        """Handler para absorcion de agua de Olivo."""
        return self._olivo_service.absorver_agua(cultivo, fecha, temperatura, humedad)

    def _absorber_agua_lechuga(self, cultivo, fecha, temperatura, humedad) -> int:
        """Handler para absorcion de agua de Lechuga."""
        return self._lechuga_service.absorver_agua(cultivo, fecha, temperatura, humedad)

    def _absorber_agua_zanahoria(self, cultivo, fecha, temperatura, humedad) -> int:
        """Handler para absorcion de agua de Zanahoria."""
        return self._zanahoria_service.absorver_agua(cultivo, fecha, temperatura, humedad)

    def _mostrar_datos_pino(self, cultivo) -> None:
        """Handler para mostracion de datos de Pino."""
        self._pino_service.mostrar_datos(cultivo)

    def _mostrar_datos_olivo(self, cultivo) -> None:
        """Handler para mostracion de datos de Olivo."""
        self._olivo_service.mostrar_datos(cultivo)

    def _mostrar_datos_lechuga(self, cultivo) -> None:
        """Handler para mostracion de datos de Lechuga."""
        self._lechuga_service.mostrar_datos(cultivo)

    def _mostrar_datos_zanahoria(self, cultivo) -> None:
        """Handler para mostracion de datos de Zanahoria."""
        self._zanahoria_service.mostrar_datos(cultivo)

    def _crecer_pino(self, cultivo) -> None:
        """Handler para crecimiento de Pino."""
        self._pino_service.crecer(cultivo)

    def _crecer_olivo(self, cultivo) -> None:
        """Handler para crecimiento de Olivo."""
        self._olivo_service.crecer(cultivo)

    def _obtener_servicio_por_tipo(self, tipo):
        """Obtiene el servicio apropiado segun el tipo de cultivo."""
        from python_forestacion.entidades.cultivos.pino import Pino
        from python_forestacion.entidades.cultivos.olivo import Olivo
        from python_forestacion.entidades.cultivos.lechuga import Lechuga
        from python_forestacion.entidades.cultivos.zanahoria import Zanahoria

        servicios = {
            Pino: self._pino_service,
            Olivo: self._olivo_service,
            Lechuga: self._lechuga_service,
            Zanahoria: self._zanahoria_service
        }
        return servicios.get(tipo)