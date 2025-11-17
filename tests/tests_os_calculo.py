import sys
sys.path.append('..')

import unittest
from app import calcular_custo_total_os 

class TestOrdemServicoCalculo(unittest.TestCase):

    def test_custo_total_com_mao_de_obra(self):
        resultado_esperado = 900.00
        resultado_real = calcular_custo_total_os(650.00, 5)
        self.assertEqual(resultado_real, resultado_esperado)

    def test_custo_sem_mao_de_obra(self):
        resultado_esperado = 120.50
        resultado_real = calcular_custo_total_os(120.50, 0)
        self.assertEqual(resultado_real, resultado_esperado)

    def test_valores_negativos_geram_erro(self):
        with self.assertRaises(ValueError):
            calcular_custo_total_os(-10.00, 2)
            
        with self.assertRaises(ValueError):
            calcular_custo_total_os(100.00, -2)

    def test_custo_com_centavos(self):
        resultado_esperado = 65.99
        resultado_real = calcular_custo_total_os(15.99, 1)
        self.assertEqual(resultado_real, resultado_esperado)

if __name__ == '__main__':
    unittest.main()