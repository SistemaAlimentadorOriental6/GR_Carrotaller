from django.test import TestCase
from CarroTaller.models import EvidenciaRegistro, FotoDetalle, Registro, DetalleCarro

class MiModeloTestCase(TestCase):
    def setUp(self):
        Registro.objects.create(nombre="Ejemplo", activo=True)

    def test_nombre_correcto(self):
        modelo = Registro.objects.get(nombre="Ejemplo")
        self.assertEqual(modelo.nombre, "Ejemplo")