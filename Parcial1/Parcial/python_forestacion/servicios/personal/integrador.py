"""
Archivo integrador generado automaticamente
Directorio: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/servicios/personal
Fecha: 2025-10-28 22:33:55
Total de archivos integrados: 2
"""

# ================================================================================
# ARCHIVO 1/2: __init__.py
# Ruta: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/servicios/personal/__init__.py
# ================================================================================

"""Paquete de servicios de personal."""

from python_forestacion.servicios.personal.trabajador_service import TrabajadorService

__all__ = [
    "TrabajadorService",
]

# ================================================================================
# ARCHIVO 2/2: trabajador_service.py
# Ruta: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/servicios/personal/trabajador_service.py
# ================================================================================

"""
Servicio para operaciones con Trabajadores.

Segun US-014 a US-017: Gestiona trabajadores, valida apto medico,
ejecuta tareas con herramientas y controla certificaciones.
"""

from datetime import date
from typing import TYPE_CHECKING, List

if TYPE_CHECKING:
    from python_forestacion.entidades.personal.trabajador import Trabajador
    from python_forestacion.entidades.personal.apto_medico import AptoMedico
    from python_forestacion.entidades.personal.tarea import Tarea
    from python_forestacion.entidades.personal.herramienta import Herramienta


class TrabajadorService:
    """
    Servicio para operaciones con trabajadores agricolas.

    Proporciona funcionalidad para gestionar trabajadores, validar apto medico,
    asignar y ejecutar tareas con herramientas certificadas.
    """

    def crear_trabajador(
        self,
        dni: int,
        nombre: str,
        apto_medico: 'AptoMedico' = None
    ) -> 'Trabajador':
        """
        Crea un trabajador con sus datos basicos.

        Args:
            dni: Documento Nacional de Identidad.
            nombre: Nombre completo del trabajador.
            apto_medico: Certificado medico (opcional).

        Returns:
            Trabajador creado.

        Raises:
            ValueError: Si DNI es negativo.
        """
        from python_forestacion.entidades.personal.trabajador import Trabajador

        return Trabajador(
            dni=dni,
            nombre=nombre,
            tareas=[],
            apto_medico=apto_medico
        )

    def asignar_apto_medico(
        self,
        trabajador: 'Trabajador',
        fecha_emision: date,
        observaciones: str = ""
    ) -> None:
        """
        Asigna un apto medico al trabajador.

        Segun US-014: El apto medico es obligatorio para trabajar.

        Args:
            trabajador: Trabajador al que asignar el apto.
            fecha_emision: Fecha de emision del certificado.
            observaciones: Observaciones medicas (opcional).
        """
        from python_forestacion.entidades.personal.apto_medico import AptoMedico

        apto = AptoMedico(
            fecha_emision=fecha_emision,
            observaciones=observaciones
        )
        trabajador.set_apto_medico(apto)
        print(f"[INFO] Apto medico asignado a {trabajador.get_nombre()}")

    def asignar_tarea(
        self,
        trabajador: 'Trabajador',
        tarea: 'Tarea'
    ) -> None:
        """
        Asigna una tarea al trabajador.

        Args:
            trabajador: Trabajador al que asignar la tarea.
            tarea: Tarea a asignar.
        """
        trabajador.agregar_tarea(tarea)
        print(f"[INFO] Tarea {tarea.get_id_tarea()} asignada a {trabajador.get_nombre()}")

    def trabajar(
        self,
        trabajador: 'Trabajador',
        fecha_actual: date,
        herramienta: 'Herramienta' = None
    ) -> bool:
        """
        Ejecuta las tareas pendientes del trabajador.

        Segun US-015 y US-017: El trabajador necesita apto medico para trabajar.
        Las tareas se ejecutan en orden descendente por ID.

        Args:
            trabajador: Trabajador que va a trabajar.
            fecha_actual: Fecha en que se ejecutan las tareas.
            herramienta: Herramienta a usar (opcional).

        Returns:
            True si pudo trabajar, False si no tiene apto medico.
        """
        # Validar apto medico
        if not trabajador.tiene_apto_medico():
            print(f"[ERROR] {trabajador.get_nombre()} no tiene apto medico vigente")
            return False

        # Obtener tareas pendientes ordenadas por ID descendente
        tareas_ordenadas = trabajador.obtener_tareas_ordenadas_por_id(descendente=True)
        tareas_pendientes = [t for t in tareas_ordenadas if t.esta_pendiente()]

        if not tareas_pendientes:
            print(f"[INFO] {trabajador.get_nombre()} no tiene tareas pendientes")
            return True

        # Ejecutar tareas
        print(f"\n[TRABAJADOR: {trabajador.get_nombre()}]")
        print(f"  DNI: {trabajador.get_dni()}")
        print(f"  Apto Medico: Vigente (desde {trabajador.get_apto_medico().get_fecha_emision()})")

        if herramienta:
            print(f"  Herramienta: {herramienta.get_nombre()}")
            print(f"  Certificacion H&S: {herramienta.get_certificacion_seguridad()}")

        print(f"\n  Ejecutando {len(tareas_pendientes)} tarea(s):")

        for tarea in tareas_pendientes:
            if tarea.get_fecha_programada() <= fecha_actual:
                print(f"    - Tarea {tarea.get_id_tarea()}: {tarea.get_descripcion()}")
                tarea.marcar_completada()
            else:
                print(f"    - Tarea {tarea.get_id_tarea()}: Aun no programada")

        print(f"  [OK] Tareas completadas")
        return True

    def mostrar_tareas(self, trabajador: 'Trabajador') -> None:
        """
        Muestra todas las tareas del trabajador.

        Args:
            trabajador: Trabajador cuyas tareas mostrar.
        """
        print(f"\n[TAREAS DE {trabajador.get_nombre()}]")

        if not trabajador.get_tareas():
            print("  No tiene tareas asignadas")
            return

        tareas_ordenadas = trabajador.obtener_tareas_ordenadas_por_id(descendente=True)

        for tarea in tareas_ordenadas:
            estado = "COMPLETADA" if not tarea.esta_pendiente() else "PENDIENTE"
            print(f"  ID {tarea.get_id_tarea()}: {tarea.get_descripcion()}")
            print(f"    Estado: {estado}")
            print(f"    Fecha: {tarea.get_fecha_programada()}")
            if tarea.get_herramienta():
                print(f"    Herramienta: {tarea.get_herramienta().get_nombre()}")

    def crear_herramienta(
        self,
        id_herramienta: int,
        nombre: str,
        certificacion_seguridad: str
    ) -> 'Herramienta':
        """
        Crea una herramienta certificada.

        Segun US-016: Herramientas tienen ID, nombre y certificacion H&S.

        Args:
            id_herramienta: Identificador unico.
            nombre: Nombre de la herramienta.
            certificacion_seguridad: Certificacion de higiene y seguridad.

        Returns:
            Herramienta creada.

        Raises:
            ValueError: Si id_herramienta es negativo.
        """
        from python_forestacion.entidades.personal.herramienta import Herramienta

        return Herramienta(
            id_herramienta=id_herramienta,
            nombre=nombre,
            certificacion_seguridad=certificacion_seguridad
        )

    def crear_tarea(
        self,
        id_tarea: int,
        fecha_programada: date,
        descripcion: str,
        herramienta: 'Herramienta' = None
    ) -> 'Tarea':
        """
        Crea una tarea para asignar a un trabajador.

        Args:
            id_tarea: Identificador unico de la tarea.
            fecha_programada: Fecha en que debe ejecutarse.
            descripcion: Descripcion de la tarea.
            herramienta: Herramienta requerida (opcional).

        Returns:
            Tarea creada.

        Raises:
            ValueError: Si id_tarea es negativo.
        """
        from python_forestacion.entidades.personal.tarea import Tarea

        return Tarea(
            id_tarea=id_tarea,
            fecha_programada=fecha_programada,
            descripcion=descripcion,
            herramienta=herramienta
        )

    def validar_puede_trabajar(self, trabajador: 'Trabajador') -> bool:
        """
        Valida si un trabajador puede trabajar.

        Args:
            trabajador: Trabajador a validar.

        Returns:
            True si tiene apto medico, False en caso contrario.
        """
        return trabajador.tiene_apto_medico()

    def obtener_trabajadores_habilitados(
        self,
        trabajadores: List['Trabajador']
    ) -> List['Trabajador']:
        """
        Filtra trabajadores que tienen apto medico vigente.

        Args:
            trabajadores: Lista de trabajadores a filtrar.

        Returns:
            Lista de trabajadores habilitados para trabajar.
        """
        return [t for t in trabajadores if t.tiene_apto_medico()]

    def obtener_trabajadores_con_tareas_pendientes(
        self,
        trabajadores: List['Trabajador']
    ) -> List['Trabajador']:
        """
        Filtra trabajadores que tienen tareas pendientes.

        Args:
            trabajadores: Lista de trabajadores a filtrar.

        Returns:
            Lista de trabajadores con tareas pendientes.
        """
        return [t for t in trabajadores if t.tiene_tareas_pendientes()]

