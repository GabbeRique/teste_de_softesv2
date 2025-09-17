from app.matematica import Calculadora


def test_subtrair2055():
    calc = Calculadora()
    assert calc.subtrair(20.0, 5.0, 5.0) == 10.0

def test_percentual10010():
    calc = Calculadora()
    assert calc.percentual(100.0, 10.0) == 90.0
    
def test_percentual9999():
    calc = Calculadora()
    # 99.99 com 12.5% de desconto → 99.99 * (1 - 0.125) = 87.49125
    assert calc.percentual(99.99, 12.5) == 87.49125

def test_arredondar123():
    calc = Calculadora()
    assert calc.arredondar(1.2345) == 1.235

def test_arredondar25():
    calc = Calculadora()
    assert calc.arredondar(2.5) == 2.5
