import os
import time
from celery import shared_task
from django.conf import settings



IMAGE_FOLDER = os.path.join(settings.BASE_DIR, 'media', 'fotosRegistro')



@shared_task
def eliminar_fotos_antiguas():
    now = time.time()
    
    try:
        files = [os.path.join(IMAGE_FOLDER, f) for f in os.listdir(IMAGE_FOLDER) if os.path.isfile(os.path.join(IMAGE_FOLDER, f))]
    except FileNotFoundError:
        print(f"❌ Carpeta no encontrada: {IMAGE_FOLDER}")
        return

    files.sort(key=lambda x: os.path.getmtime(x))
    fotos_antiguas = [f for f in files if now - os.path.getmtime(f) > 7 * 86400]

    eliminadas = 0
    if len(files) > 8:
        for foto in fotos_antiguas:
            if len(files) <= 8:
                break
            try:
                os.remove(foto)
                files.remove(foto)
                eliminadas += 1
                print(f"🗑️ Imagen eliminada: {foto}")
            except Exception as e:
                print(f"⚠️ No se pudo eliminar {foto}: {e}")
    
    print(f"✅ Proceso completado. Total imágenes eliminadas: {eliminadas}")