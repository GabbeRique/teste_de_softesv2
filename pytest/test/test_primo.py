from app.primo import eh_primo

def test_primo_2():
    assert eh_primo(2) == True

def test_primo_17():
    assert eh_primo(17) == True

def test_nao_primo_1():
    assert eh_primo(1) == False

def test_nao_primo_9():
    assert eh_primo(9) == False

def test_nao_primo_25():
    assert eh_primo(25) == False
