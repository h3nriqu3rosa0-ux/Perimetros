import math
import unittest

from calculos_geometricos import FIGURAS, _area_triangulo, interpretar_medida


class TesteGeometria(unittest.TestCase):
    def test_formulas_de_todas_as_figuras(self):
        casos = {
            "Perímetro": [
                ({"Lado": 5}, 20),
                ({"Base": 4, "Altura": 3}, 14),
                ({"Raio": 2}, 4 * math.pi),
                ({"Lado A": 3, "Lado B": 4, "Lado C": 5}, 12),
                ({"Base": 4, "Lado": 3}, 14),
                ({"Base maior": 5, "Base menor": 3, "Lado A": 2, "Lado B": 2}, 12),
                ({"Lado": 3}, 12),
            ],
            "Área": [
                ({"Lado": 5}, 25),
                ({"Base": 4, "Altura": 3}, 12),
                ({"Raio": 2}, 4 * math.pi),
                ({"Lado A": 3, "Lado B": 4, "Lado C": 5}, 6),
                ({"Base": 4, "Altura": 3}, 12),
                ({"Base maior": 5, "Base menor": 3, "Altura": 4}, 16),
                ({"Diagonal maior": 6, "Diagonal menor": 4}, 12),
            ],
            "Volume": [
                ({"Aresta": 3}, 27),
                ({"Comprimento": 2, "Largura": 3, "Altura": 4}, 24),
                ({"Raio": 3}, 36 * math.pi),
                ({"Raio": 2, "Altura": 3}, 12 * math.pi),
                ({"Raio": 2, "Altura": 3}, 4 * math.pi),
                ({"Lado da base": 3, "Altura": 6}, 18),
            ],
        }
        for categoria, figuras in casos.items():
            with self.subTest(categoria=categoria):
                self.assertEqual(len(FIGURAS[categoria]), len(figuras))
                for figura, (medidas, esperado) in zip(FIGURAS[categoria], figuras):
                    with self.subTest(figura=figura.nome):
                        self.assertAlmostEqual(figura.calcular(medidas), esperado)

    def test_perimetro_do_quadrado(self):
        figura = FIGURAS["Perímetro"][0]
        self.assertEqual(figura.calcular({"Lado": 5}), 20)

    def test_area_do_circulo(self):
        figura = FIGURAS["Área"][2]
        self.assertAlmostEqual(figura.calcular({"Raio": 2}), 4 * math.pi)

    def test_area_do_triangulo_3_4_5(self):
        self.assertEqual(_area_triangulo({"Lado A": 3, "Lado B": 4, "Lado C": 5}), 6)

    def test_volume_do_cilindro(self):
        figura = next(figura for figura in FIGURAS["Volume"] if figura.nome == "Cilindro")
        self.assertAlmostEqual(figura.calcular({"Raio": 2, "Altura": 3}), 12 * math.pi)

    def test_numero_decimal_com_virgula(self):
        self.assertEqual(interpretar_medida("1.234,5"), 1234.5)

    def test_rejeita_medida_zero(self):
        with self.assertRaises(ValueError):
            interpretar_medida("0")

    def test_rejeita_triangulo_impossivel(self):
        with self.assertRaises(ValueError):
            _area_triangulo({"Lado A": 1, "Lado B": 2, "Lado C": 8})


if __name__ == "__main__":
    unittest.main()
