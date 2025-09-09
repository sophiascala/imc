import pytest
from calculadora_imc import calcular_imc  

def test_calculo_imc_normal():
    nome, classificacao = calcular_imc(1.75, 70, "João")
    assert nome == "João"
    assert classificacao == "Peso normal"

def test_calculo_imc_abaixo_do_peso():
    nome, classificacao = calcular_imc(1.70, 50, "Maria")
    assert nome == "Maria"
    assert classificacao == "Abaixo do peso"

def test_calculo_imc_obesidade():
    nome, classificacao = calcular_imc(1.80, 105, "Pedro")
    assert nome == "Pedro"
    assert classificacao == "Obesidade grau I"

def test_altura_em_cm():
    nome, classificacao = calcular_imc(175, 70, "Carlos")
    assert classificacao == "Peso normal"

def test_valores_limites():

    # Limite entre Abaixo do peso e Peso normal (IMC 18.5)
    _, classificacao_limite1 = calcular_imc(1.70, 53.55, "Teste1")
    assert classificacao_limite1 == "Peso normal"
    
    # Limite entre Peso normal e Sobrepeso (IMC 24.9)
    _, classificacao_limite2 = calcular_imc(1.70, 71.91, "Teste2")
    assert classificacao_limite2 == "Peso normal"
    
    # Limite entre Sobrepeso e Obesidade I (IMC 29.9)
    _, classificacao_limite3 = calcular_imc(1.70, 86.4, "Teste3")
    assert classificacao_limite3 == "Sobrepeso"