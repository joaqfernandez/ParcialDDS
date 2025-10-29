"""
Archivo integrador generado automaticamente
Directorio: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/servicios/cultivos
Fecha: 2025-10-28 22:33:55
Total de archivos integrados: 8
"""

# ================================================================================
# ARCHIVO 1/8: __init__.py
# Ruta: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/servicios/cultivos/__init__.py
# ================================================================================

"""Paquete de servicios de cultivos."""

from python_forestacion.servicios.cultivos.cultivo_service import CultivoService
from python_forestacion.servicios.cultivos.arbol_service import ArbolService
from python_forestacion.servicios.cultivos.pino_service import PinoService
from python_forestacion.servicios.cultivos.olivo_service import OlivoService
from python_forestacion.servicios.cultivos.lechuga_service import LechugaService
from python_forestacion.servicios.cultivos.zanahoria_service import ZanahoriaService
from python_forestacion.servicios.cultivos.cultivo_service_registry import (
    CultivoServiceRegistry
)

__all__ = [
    "CultivoService",
    "ArbolService",
    "PinoService",
    "OlivoService",
    "LechugaService",
    "ZanahoriaService",
    "CultivoServiceRegistry",
]

# ================================================================================
# ARCHIVO 2/8: arbol_service.py
# Ruta: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/servicios/cultivos/arbol_service.py
# ================================================================================

"""
Servicio base para operaciones con arboles.

Extiende CultivoService agregando funcionalidad especifica para arboles,
como crecimiento en altura.
"""

from typing import TYPE_CHECKING
from python_forestacion.servicios.cultivos.cultivo_service import CultivoService

if TYPE_CHECKING:
    from python_forestacion.entidades.cultivos.arbol import Arbol
    from python_forestacion.patrones.strategy.absorcion_agua_strategy import (
        AbsorcionAguaStrategy
    )


class ArbolService(CultivoService):
    """
    Servicio base para operaciones con arboles.

    Los arboles tienen altura y pueden crecer. Este servicio proporciona
    funcionalidad comun a todos los arboles (Pino, Olivo).

    Attributes:
        _crecimiento_por_riego: Incremento de altura en metros por riego.
    """

    def __init__(
        self,
        estrategia_absorcion: 'AbsorcionAguaStrategy',
        crecimiento_por_riego: float
    ):
        """
        Inicializa el servicio de arbol con estrategia y crecimiento.

        Args:
            estrategia_absorcion: Estrategia de absorcion de agua.
            crecimiento_por_riego: Incremento de altura en metros por riego.
        """
        super().__init__(estrategia_absorcion)
        self._crecimiento_por_riego = crecimiento_por_riego

    def crecer(self, arbol: 'Arbol') -> None:
        """
        Aumenta la altura del arbol.

        Args:
            arbol: Arbol que crece.
        """
        altura_actual = arbol.get_altura()
        arbol.set_altura(altura_actual + self._crecimiento_por_riego)

    def mostrar_datos(self, arbol: 'Arbol') -> None:
        """
        Muestra los datos del arbol en consola.

        Args:
            arbol: Arbol a mostrar.
        """
        super().mostrar_datos(arbol)
        print(f"  Altura: {arbol.get_altura():.2f}m")

# ================================================================================
# ARCHIVO 3/8: cultivo_service.py
# Ruta: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/servicios/cultivos/cultivo_service.py
# ================================================================================

"""
Servicio base para operaciones con cultivos.

Define la logica comun a todos los servicios de cultivos, incluyendo
absorcion de agua usando el patron Strategy.

Segun US-TECH-004: Los servicios reciben la estrategia de absorcion
via constructor (inyeccion de dependencias) y delegan el calculo.
"""

from abc import ABC
from datetime import date
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from python_forestacion.entidades.cultivos.cultivo import Cultivo
    from python_forestacion.patrones.strategy.absorcion_agua_strategy import (
        AbsorcionAguaStrategy
    )


class CultivoService(ABC):
    """
    Servicio base abstracto para operaciones con cultivos.

    Esta clase proporciona funcionalidad comun a todos los servicios de cultivos,
    incluyendo absorcion de agua mediante el patron Strategy. Las subclases
    pueden personalizar el comportamiento mediante herencia.

    Attributes:
        _estrategia_absorcion: Estrategia de absorcion de agua inyectada.
    """

    def __init__(self, estrategia_absorcion: 'AbsorcionAguaStrategy'):
        """
        Inicializa el servicio con una estrategia de absorcion.

        Args:
            estrategia_absorcion: Estrategia para calcular absorcion de agua.
        """
        self._estrategia_absorcion = estrategia_absorcion

    def absorver_agua(
        self,
        cultivo: 'Cultivo',
        fecha: date,
        temperatura: float,
        humedad: float
    ) -> int:
        """
        Calcula y aplica la absorcion de agua del cultivo.

        Este metodo delega el calculo a la estrategia inyectada (patron Strategy),
        luego actualiza el agua del cultivo con la cantidad absorbida.

        Args:
            cultivo: Cultivo que absorbe agua.
            fecha: Fecha actual para calculo seasonal.
            temperatura: Temperatura ambiente en grados Celsius.
            humedad: Humedad ambiente en porcentaje.

        Returns:
            Cantidad de agua absorbida en litros.
        """
        # Delegar calculo a la estrategia (patron Strategy)
        agua_absorbida = self._estrategia_absorcion.calcular_absorcion(
            fecha=fecha,
            temperatura=temperatura,
            humedad=humedad,
            cultivo=cultivo
        )

        # Actualizar agua del cultivo
        agua_actual = cultivo.get_agua()
        cultivo.set_agua(agua_actual + agua_absorbida)

        return agua_absorbida

    def mostrar_datos(self, cultivo: 'Cultivo') -> None:
        """
        Muestra los datos basicos del cultivo en consola.

        Las subclases pueden sobrescribir este metodo para agregar
        informacion especifica del tipo de cultivo.

        Args:
            cultivo: Cultivo a mostrar.
        """
        print(f"  Agua: {cultivo.get_agua()}L")
        print(f"  Superficie: {cultivo.get_superficie()}m²")

# ================================================================================
# ARCHIVO 4/8: cultivo_service_registry.py
# Ruta: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/servicios/cultivos/cultivo_service_registry.py
# ================================================================================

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

# ================================================================================
# ARCHIVO 5/8: lechuga_service.py
# Ruta: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/servicios/cultivos/lechuga_service.py
# ================================================================================

"""
Servicio para operaciones con Lechugas.

Segun US-006 y US-TECH-004: Lechuga usa AbsorcionConstanteStrategy
con 1L constante todo el año.
"""

from typing import TYPE_CHECKING
from python_forestacion.servicios.cultivos.cultivo_service import CultivoService
from python_forestacion.patrones.strategy.impl.absorcion_constante_strategy import (
    AbsorcionConstanteStrategy
)
from python_forestacion.constantes import ABSORCION_CONSTANTE_LECHUGA

if TYPE_CHECKING:
    from python_forestacion.entidades.cultivos.lechuga import Lechuga


class LechugaService(CultivoService):
    """
    Servicio para operaciones especificas con Lechugas.

    Las lechugas absorben una cantidad constante de agua (1L) independientemente
    de la temporada o condiciones ambientales.
    """

    def __init__(self):
        """
        Inicializa el servicio de Lechuga con estrategia constante.

        Inyeccion de dependencias: AbsorcionConstanteStrategy se inyecta
        en el constructor (patron Strategy).
        """
        super().__init__(
            estrategia_absorcion=AbsorcionConstanteStrategy(
                cantidad_constante=ABSORCION_CONSTANTE_LECHUGA
            )
        )

    def mostrar_datos(self, lechuga: 'Lechuga') -> None:
        """
        Muestra los datos de la lechuga en consola.

        Args:
            lechuga: Lechuga a mostrar.
        """
        print(f"[LECHUGA]")
        print(f"  Variedad: {lechuga.get_variedad()}")
        print(f"  Invernadero: {'Si' if lechuga.get_invernadero() else 'No'}")
        super().mostrar_datos(lechuga)

# ================================================================================
# ARCHIVO 6/8: olivo_service.py
# Ruta: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/servicios/cultivos/olivo_service.py
# ================================================================================

"""
Servicio para operaciones con Olivos.

Segun US-005 y US-TECH-004: Olivo usa AbsorcionSeasonalStrategy
(5L en verano, 2L en invierno) y crece 0.01m por riego.
"""

from typing import TYPE_CHECKING
from python_forestacion.servicios.cultivos.arbol_service import ArbolService
from python_forestacion.patrones.strategy.impl.absorcion_seasonal_strategy import (
    AbsorcionSeasonalStrategy
)
from python_forestacion.constantes import CRECIMIENTO_OLIVO_POR_RIEGO

if TYPE_CHECKING:
    from python_forestacion.entidades.cultivos.olivo import Olivo


class OlivoService(ArbolService):
    """
    Servicio para operaciones especificas con Olivos.

    Los olivos absorben agua de forma seasonal y crecen 0.01m por riego.
    """

    def __init__(self):
        """
        Inicializa el servicio de Olivo con estrategia seasonal.

        Inyeccion de dependencias: AbsorcionSeasonalStrategy se inyecta
        en el constructor (patron Strategy).
        """
        super().__init__(
            estrategia_absorcion=AbsorcionSeasonalStrategy(),
            crecimiento_por_riego=CRECIMIENTO_OLIVO_POR_RIEGO
        )

    def mostrar_datos(self, olivo: 'Olivo') -> None:
        """
        Muestra los datos del olivo en consola.

        Args:
            olivo: Olivo a mostrar.
        """
        print(f"[OLIVO]")
        print(f"  Tipo Aceituna: {olivo.get_tipo_aceituna().value}")
        super().mostrar_datos(olivo)

# ================================================================================
# ARCHIVO 7/8: pino_service.py
# Ruta: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/servicios/cultivos/pino_service.py
# ================================================================================

"""
Servicio para operaciones con Pinos.

Segun US-004 y US-TECH-004: Pino usa AbsorcionSeasonalStrategy
(5L en verano, 2L en invierno) y crece 0.10m por riego.
"""

from typing import TYPE_CHECKING
from python_forestacion.servicios.cultivos.arbol_service import ArbolService
from python_forestacion.patrones.strategy.impl.absorcion_seasonal_strategy import (
    AbsorcionSeasonalStrategy
)
from python_forestacion.constantes import CRECIMIENTO_PINO_POR_RIEGO

if TYPE_CHECKING:
    from python_forestacion.entidades.cultivos.pino import Pino


class PinoService(ArbolService):
    """
    Servicio para operaciones especificas con Pinos.

    Los pinos absorben agua de forma seasonal (mas en verano, menos en invierno)
    y crecen 0.10m por cada riego.
    """

    def __init__(self):
        """
        Inicializa el servicio de Pino con estrategia seasonal.

        Inyeccion de dependencias: AbsorcionSeasonalStrategy se inyecta
        en el constructor (patron Strategy).
        """
        super().__init__(
            estrategia_absorcion=AbsorcionSeasonalStrategy(),
            crecimiento_por_riego=CRECIMIENTO_PINO_POR_RIEGO
        )

    def mostrar_datos(self, pino: 'Pino') -> None:
        """
        Muestra los datos del pino en consola.

        Args:
            pino: Pino a mostrar.
        """
        print(f"[PINO]")
        print(f"  Variedad: {pino.get_variedad()}")
        super().mostrar_datos(pino)

# ================================================================================
# ARCHIVO 8/8: zanahoria_service.py
# Ruta: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/servicios/cultivos/zanahoria_service.py
# ================================================================================

"""
Servicio para operaciones con Zanahorias.

Segun US-007 y US-TECH-004: Zanahoria usa AbsorcionConstanteStrategy
con 2L constante todo el año.
"""

from typing import TYPE_CHECKING
from python_forestacion.servicios.cultivos.cultivo_service import CultivoService
from python_forestacion.patrones.strategy.impl.absorcion_constante_strategy import (
    AbsorcionConstanteStrategy
)
from python_forestacion.constantes import ABSORCION_CONSTANTE_ZANAHORIA

if TYPE_CHECKING:
    from python_forestacion.entidades.cultivos.zanahoria import Zanahoria


class ZanahoriaService(CultivoService):
    """
    Servicio para operaciones especificas con Zanahorias.

    Las zanahorias absorben una cantidad constante de agua (2L) independientemente
    de la temporada o condiciones ambientales.
    """

    def __init__(self):
        """
        Inicializa el servicio de Zanahoria con estrategia constante.

        Inyeccion de dependencias: AbsorcionConstanteStrategy se inyecta
        en el constructor (patron Strategy).
        """
        super().__init__(
            estrategia_absorcion=AbsorcionConstanteStrategy(
                cantidad_constante=ABSORCION_CONSTANTE_ZANAHORIA
            )
        )

    def mostrar_datos(self, zanahoria: 'Zanahoria') -> None:
        """
        Muestra los datos de la zanahoria en consola.

        Args:
            zanahoria: Zanahoria a mostrar.
        """
        print(f"[ZANAHORIA]")
        print(f"  Baby Carrot: {'Si' if zanahoria.get_baby_carrot() else 'No'}")
        print(f"  Invernadero: {'Si' if zanahoria.get_invernadero() else 'No'}")
        super().mostrar_datos(zanahoria)

