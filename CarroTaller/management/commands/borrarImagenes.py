from django.core.management.base import BaseCommand
from django.utils import timezone
from datetime import timedelta
from CarroTaller.models import EvidenciaRegistro
import os

class Command(BaseCommand):
    help = 'Borra fotos antiguas (más de 7 días) siempre que queden al menos 4 registros (16 fotos).'

    def handle(self, *args, **options):
        total_fotos = EvidenciaRegistro.objects.count()
        self.stdout.write(f'\n📸 Total de fotos en el sistema: {total_fotos}')

        if total_fotos <= 16:
            self.stdout.write('⚠️ No se puede borrar nada. Hay 16 fotos o menos.\n')
            return

        hoy = timezone.now().date()
        fecha_corte = hoy - timedelta(days=7)
        self.stdout.write(f'📆 Fecha de corte: {fecha_corte}')

        candidatas = EvidenciaRegistro.objects.filter(fecha__lte=fecha_corte).order_by('fecha')
        total_candidatas = candidatas.count()

        if total_candidatas == 0:
            self.stdout.write('✅ No hay registros con más de 7 días. Nada que borrar.\n')
            return

        fotos_a_borrar = total_fotos - 16  # Borrar solo el exceso
        self.stdout.write(f'🗂️ Registros candidatos (antiguos): {total_candidatas}')
        self.stdout.write(f'🧮 Fotos que se pueden borrar (exceso): {fotos_a_borrar}\n')

        fotos_borradas = 0
        registros_borrados = 0

        for ev in candidatas:
            if fotos_borradas >= fotos_a_borrar:
                break

            ruta = ev.ruta.path
            if os.path.isfile(ruta):
                try:
                    os.remove(ruta)
                    fotos_borradas += 1
                    self.stdout.write(f'✅ Foto {ev.pk} eliminada: {ruta}')
                    ev.delete()
                    registros_borrados += 1
                except Exception as e:
                    self.stdout.write(f'❌ Error al eliminar foto {ev.pk}: {e}')
            else:
                self.stdout.write(f'⚠️ Archivo no encontrado: {ruta}')
                ev.delete()
                registros_borrados += 1

        if fotos_borradas == 0:
            self.stdout.write('\nℹ️ No se eliminaron fotos (ya está optimizado).')
        else:
            self.stdout.write(f'\n🧹 Limpieza completada. Se eliminaron {fotos_borradas} fotos de {registros_borrados} registros.')
        self.stdout.write('🟢 Proceso finalizado.\n')
    
    
    
    # def handle(self, *args, **options):
    #     modo_prueba = True  # ← Activa modo prueba (no borra nada)

    #     total_fotos = EvidenciaRegistro.objects.count()
    #     self.stdout.write(f'\n📸 Total de fotos en el sistema: {total_fotos}')

    #     if total_fotos <= 16:
    #         self.stdout.write('⚠️ No se puede borrar nada. Hay 16 fotos o menos.\n')
    #         return

    #     hoy = timezone.now().date()
    #     fecha_corte = hoy - timedelta(days=7)
    #     self.stdout.write(f'📆 Fecha de corte: {fecha_corte}')

    #     candidatas = EvidenciaRegistro.objects.filter(fecha__lte=fecha_corte).order_by('fecha')
    #     total_candidatas = candidatas.count()

    #     if total_candidatas == 0:
    #         self.stdout.write('✅ No hay registros con más de 7 días. Nada que borrar.\n')
    #         return

    #     fotos_a_borrar = total_fotos - 16
    #     self.stdout.write(f'🗂️ Registros candidatos (antiguos): {total_candidatas}')
    #     self.stdout.write(f'🧮 Fotos que se pueden borrar (exceso): {fotos_a_borrar}\n')

    #     fotos_borradas = 0
    #     registros_borrados = 0

    #     for ev in candidatas:
    #         if fotos_borradas >= fotos_a_borrar:
    #             break

    #         ruta = ev.ruta.path
    #         if os.path.isfile(ruta):
    #             self.stdout.write(f'🧪 Simulando eliminación de foto {ev.pk}: {ruta}')
    #             if not modo_prueba:
    #                 try:
    #                     os.remove(ruta)
    #                     fotos_borradas += 1
    #                     self.stdout.write(f'✅ Foto {ev.pk} eliminada: {ruta}')
    #                     ev.delete()
    #                     registros_borrados += 1
    #                 except Exception as e:
    #                     self.stdout.write(f'❌ Error al eliminar foto {ev.pk}: {e}')
    #             else:
    #                 fotos_borradas += 1
    #                 registros_borrados += 1
    #         else:
    #             self.stdout.write(f'⚠️ Archivo no encontrado: {ruta}')
    #             if not modo_prueba:
    #                 ev.delete()
    #             registros_borrados += 1

    #     self.stdout.write(f'\n🧪 Modo prueba: {fotos_borradas} fotos *simuladas* para eliminar de {registros_borrados} registros.')
    #     self.stdout.write('🟢 Proceso finalizado.\n')