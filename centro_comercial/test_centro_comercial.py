import unittest
from centroComercial import CentroComercial

class TestCentroComercial(unittest.TestCase):

    def setUp(self):
        """Este método crea un centro comercial limpio antes de cada test."""
        self.cc = CentroComercial()

    def test_estado_inicial(self):
        """Prueba que al empezar todos los locales estén libres."""
        locales_totales = len(self.cc.locales)
        alquilados = sum(1 for l in self.cc.locales.values() if l.alquilado)
        libres = sum(1 for l in self.cc.locales.values() if not l.alquilado)
        ingresos = sum(l.alquiler for l in self.cc.locales.values() if l.alquilado)

        self.assertEqual(locales_totales, 13) # 8 arriba + 5 abajo = 13 locales
        self.assertEqual(alquilados, 0)
        self.assertEqual(libres, 13)
        self.assertEqual(ingresos, 0)

    def test_alquilar_un_local(self):
        """Prueba que al alquilar un local, los contadores cambien."""
        self.cc.cambiar_estado_local("Local_1_1", alquilar=True)

        alquilados = sum(1 for l in self.cc.locales.values() if l.alquilado)
        libres = sum(1 for l in self.cc.locales.values() if not l.alquilado)
        ingresos = sum(l.alquiler for l in self.cc.locales.values() if l.alquilado)

        self.assertEqual(alquilados, 1)
        self.assertEqual(libres, 12)
        self.assertEqual(ingresos, 900)

    def test_porcentaje_ocupacion_falla(self):
        """Prueba el cálculo del porcentaje de ocupación."""
        # Al principio, 0 de 13 locales ocupados = 0%
        self.assertEqual(self.cc.calcular_porcentaje_ocupacion(), 0.0)

        # Alquilamos 1 de los 13 locales -> (1 / 13) * 100 = 7.69%
        self.cc.cambiar_estado_local("Local_1_1", alquilar=True)
        self.assertEqual(round(self.cc.calcular_porcentaje_ocupacion(), 2), 7.69)