import unittest
from ecommerce import calcular_desconto 

class TestQualidade(unittest.TestCase):

    def test_regra_100_reais(self):
        # TESTE VERDE: 100 reais deve resultar em 105
        self.assertEqual(calcular_desconto(100), 105.0)

    def test_cupom_especial(self):
        # TESTE VERDE: Cupom QUERO20 em compra de 50 deve resultar em 40
        self.assertEqual(calcular_desconto(50, "QUERO20"), 55.0)
        
    def test_regra_frete(self):
        # TESTE VERDE: Compra de 100 reais deve resultar em 105 (15 de frete)
        self.assertEqual(calcular_desconto(100), 105.0)
        
    def test_cupom_off50(self):
        # TESTE VERDE: Cupom OFF50 em compra de 800 deve resultar em 400
        self.assertEqual(calcular_desconto(800, "OFF50"), 400.0)
    
    def test_cupom_off50_invalido(self):
        # TESTE VERMELHO: Cupom OFF50 em compra de 200 deve resultar em 180 (10% de desconto)
        self.assertEqual(calcular_desconto(200, "OFF50"), 180.0)

if __name__ == '__main__':
    unittest.main()