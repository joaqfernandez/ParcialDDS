"""
Sistema de Gestion Forestal - Demo Completa.

Este archivo demuestra todas las funcionalidades del sistema:
- Patrones de diseno: Singleton, Factory, Observer, Strategy
- Gestion de cultivos y plantaciones
- Sistema de riego automatizado con threading
- Persistencia con Pickle
- Operaciones de negocio de alto nivel

Version: 1.0.0
Fecha: Octubre 2025
"""

import time
from datetime import date

import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

# Servicios
from python_forestacion.servicios.terrenos.tierra_service import TierraService
from python_forestacion.servicios.terrenos.plantacion_service import PlantacionService
from python_forestacion.servicios.terrenos.registro_forestal_service import (
    RegistroForestalService
)
from python_forestacion.servicios.personal.trabajador_service import TrabajadorService
from python_forestacion.servicios.negocio.fincas_service import FincasService
from python_forestacion.servicios.cultivos.cultivo_service_registry import (
    CultivoServiceRegistry
)

# Riego
from python_forestacion.riego.temperatura_reader_task import TemperaturaReaderTask
from python_forestacion.riego.humedad_reader_task import HumedadReaderTask
from python_forestacion.riego.control_riego_task import ControlRiegoTask

# Entidades (para tipos)
from python_forestacion.entidades.cultivos.pino import Pino
from python_forestacion.entidades.cultivos.olivo import Olivo

# Constantes
from python_forestacion.constantes import DURACION_SISTEMA_RIEGO


def main():
    """
    Funcion principal que demuestra el sistema completo.
    """
    print("=" * 60)
    print("SISTEMA DE GESTION FORESTAL")
    print("Version 1.0.0 - Octubre 2025")
    print("=" * 60)

    # =========================================================================
    # 1. PATRON SINGLETON - Instancia unica compartida
    # =========================================================================
    print("\n[1] PATRON SINGLETON")
    print("-" * 60)

    registry1 = CultivoServiceRegistry.get_instance()
    registry2 = CultivoServiceRegistry.get_instance()

    print(f"Registry 1 ID: {id(registry1)}")
    print(f"Registry 2 ID: {id(registry2)}")
    print(f"Son la misma instancia: {registry1 is registry2}")

    # =========================================================================
    # 2. CREAR TERRENO Y PLANTACION
    # =========================================================================
    print("\n[2] CREACION DE TERRENO Y PLANTACION")
    print("-" * 60)

    tierra_service = TierraService()
    terreno = tierra_service.crear_tierra_con_plantacion(
        id_padron_catastral=1,
        superficie=10000.0,
        domicilio="Agrelo, Mendoza",
        nombre_plantacion="Finca del Madero"
    )

    plantacion = terreno.get_finca()
    print(f"[OK] Terreno creado: Padron {terreno.get_id_padron_catastral()}")
    print(f"[OK] Plantacion creada: {plantacion.get_nombre()}")

    # =========================================================================
    # 3. PATRON FACTORY METHOD - Plantar cultivos
    # =========================================================================
    print("\n[3] PATRON FACTORY METHOD - Plantacion")
    print("-" * 60)

    plantacion_service = PlantacionService()

    # El cliente NO conoce clases concretas, solo usa especies
    plantacion_service.plantar(plantacion, "Pino", 5)
    plantacion_service.plantar(plantacion, "Olivo", 5)
    plantacion_service.plantar(plantacion, "Lechuga", 5)
    plantacion_service.plantar(plantacion, "Zanahoria", 5)

    plantacion_service.mostrar_estado(plantacion)

    # =========================================================================
    # 4. CREAR REGISTRO FORESTAL
    # =========================================================================
    print("\n[4] REGISTRO FORESTAL")
    print("-" * 60)

    registro_service = RegistroForestalService()
    registro = registro_service.crear_registro(
        id_padron=1,
        tierra=terreno,
        plantacion=plantacion,
        propietario="Juan Perez",
        avaluo=50309233.55
    )

    registro.mostrar_registro()

    # =========================================================================
    # 5. GESTION DE PERSONAL
    # =========================================================================
    print("\n[5] GESTION DE PERSONAL")
    print("-" * 60)

    trabajador_service = TrabajadorService()

    # Crear trabajador
    trabajador = trabajador_service.crear_trabajador(
        dni=12345678,
        nombre="Carlos Rodriguez"
    )

    # Asignar apto medico
    trabajador_service.asignar_apto_medico(
        trabajador=trabajador,
        fecha_emision=date(2025, 1, 15),
        observaciones="Apto para tareas agricolas"
    )

    # Crear herramienta
    herramienta = trabajador_service.crear_herramienta(
        id_herramienta=1,
        nombre="Pala",
        certificacion_seguridad="ISO-9001"
    )

    # Crear y asignar tareas
    tarea1 = trabajador_service.crear_tarea(
        id_tarea=101,
        fecha_programada=date.today(),
        descripcion="Regar sector norte",
        herramienta=herramienta
    )

    tarea2 = trabajador_service.crear_tarea(
        id_tarea=102,
        fecha_programada=date.today(),
        descripcion="Podar arboles",
        herramienta=None
    )

    trabajador_service.asignar_tarea(trabajador, tarea1)
    trabajador_service.asignar_tarea(trabajador, tarea2)

    # Ejecutar trabajo
    trabajador_service.trabajar(trabajador, date.today(), herramienta)

    # Asignar trabajador a plantacion
    plantacion.agregar_trabajador(trabajador)

    # =========================================================================
    # 6. PATRON OBSERVER + THREADING - Sistema de Riego
    # =========================================================================
    print("\n[6] PATRON OBSERVER + THREADING - Sistema de Riego")
    print("-" * 60)

    # Crear sensores (Observable[float])
    sensor_temperatura = TemperaturaReaderTask()
    sensor_humedad = HumedadReaderTask()

    # Crear controlador (Observer[float])
    controlador = ControlRiegoTask(
        sensor_temperatura=sensor_temperatura,
        sensor_humedad=sensor_humedad,
        plantacion=plantacion,
        plantacion_service=plantacion_service
    )

    print(f"[INFO] Iniciando sistema de riego por {DURACION_SISTEMA_RIEGO} segundos...")

    # Iniciar threads
    sensor_temperatura.start()
    sensor_humedad.start()
    controlador.start()

    # Esperar duracion configurada
    time.sleep(DURACION_SISTEMA_RIEGO)

    # Detener threads de forma segura
    print("\n[INFO] Deteniendo sistema de riego...")
    sensor_temperatura.detener()
    sensor_humedad.detener()
    controlador.detener()

    # Esperar a que terminen
    sensor_temperatura.join(timeout=2)
    sensor_humedad.join(timeout=2)
    controlador.join(timeout=2)

    print("[OK] Sistema de riego detenido")

    # =========================================================================
    # 7. PATRON STRATEGY - Absorcion diferenciada
    # =========================================================================
    print("\n[7] PATRON STRATEGY - Absorcion de Agua")
    print("-" * 60)

    print("\nAbsorcion manual de algunos cultivos:")
    registry = CultivoServiceRegistry.get_instance()

    for i, cultivo in enumerate(plantacion.get_cultivos()[:4], 1):
        agua_antes = cultivo.get_agua()
        agua_absorbida = registry.absorber_agua(
            cultivo=cultivo,
            fecha=date.today(),
            temperatura=25.0,
            humedad=45.0
        )
        print(f"  Cultivo {i}: +{agua_absorbida}L (total: {cultivo.get_agua()}L)")

    # =========================================================================
    # 8. OPERACIONES DE NEGOCIO - Cosecha y Fumigacion
    # =========================================================================
    print("\n[8] OPERACIONES DE NEGOCIO")
    print("-" * 60)

    fincas_service = FincasService()

    # Cosechar pinos (tipado)
    paquete_pinos = fincas_service.cosechar_por_tipo(plantacion, Pino)
    print(f"[COSECHA] Cosechados {paquete_pinos.obtener_cantidad()} Pinos")

    # Cosechar olivos (tipado)
    paquete_olivos = fincas_service.cosechar_por_tipo(plantacion, Olivo)
    print(f"[COSECHA] Cosechados {paquete_olivos.obtener_cantidad()} Olivos")

    # Fumigar plantacion
    fincas_service.fumigar_plantacion(plantacion, "Pesticida Organico XYZ")

    # =========================================================================
    # 9. MOSTRAR CULTIVOS CON REGISTRY
    # =========================================================================
    print("\n[9] MOSTRAR CULTIVOS (Registry Dispatch)")
    print("-" * 60)

    for i, cultivo in enumerate(plantacion.get_cultivos()[:4], 1):
        print(f"\nCultivo #{i}:")
        registry.mostrar_datos(cultivo)

    # =========================================================================
    # 10. PERSISTENCIA CON PICKLE
    # =========================================================================
    print("\n[10] PERSISTENCIA CON PICKLE")
    print("-" * 60)

    # Guardar registro
    archivo = registro_service.guardar(registro)
    print(f"[OK] Registro guardado en: {archivo}")

    # Cargar registro
    registro_cargado = registro_service.cargar("Juan Perez")
    if registro_cargado:
        print(f"[OK] Registro cargado exitosamente")
        print(f"     Propietario: {registro_cargado.get_propietario()}")
        print(f"     Avaluo: {registro_cargado.get_avaluo()}")

    # =========================================================================
    # RESUMEN FINAL
    # =========================================================================
    print("\n" + "=" * 60)
    print("RESUMEN DEL SISTEMA")
    print("=" * 60)
    print(f"Terreno:           Padron {terreno.get_id_padron_catastral()}")
    print(f"Plantacion:        {plantacion.get_nombre()}")
    print(f"Cultivos plantados: {len(plantacion.get_cultivos())}")
    print(f"Superficie ocupada: {plantacion.get_superficie_ocupada():.2f}m²")
    print(f"Agua disponible:   {plantacion.get_agua_disponible()}L")
    print(f"Trabajadores:      {len(plantacion.get_trabajadores())}")
    print(f"Propietario:       {registro.get_propietario()}")
    print(f"Avaluo:            ${registro.get_avaluo():,.2f}")

    print("\n" + "=" * 60)
    print("EJEMPLO COMPLETADO EXITOSAMENTE")
    print("=" * 60)


if __name__ == "__main__":
    main()