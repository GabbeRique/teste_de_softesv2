from app.cpf import valida_cpf

def test_cpf_valido():
    assert valida_cpf("52998224725") == True  

def test_cpf_invalido_digito():
    assert valida_cpf("52998224726") == False  

def test_cpf_com_menos_de_11():
    assert valida_cpf("12345678") == False  

def test_cpf_mais_de_11():
    assert valida_cpf("52998224725123") == False  

def test_cpf_repetido():
    assert valida_cpf("11111111111") == False  
