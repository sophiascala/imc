def calcular_imc(altura, peso, nome):
    if not isinstance(altura, (int, float)) or not isinstance(peso, (int, float)):
        return "Erro: Altura e peso devem seguir os valores numéricos: inteiro ou float."

    # Garante que a altura seja em metros
    if altura > 3:  
        altura /= 100
        
    # Cálculo do IMC
    imc = peso / (altura ** 2)

    # Classificação do resultado do IMC
    if imc < 18.5:
        classificacao = "Abaixo do peso"
    elif 18.5 <= imc <= 24.9:
        classificacao = "Peso normal"
    elif 25.0 <= imc <= 29.9:
        classificacao = "Sobrepeso"
    elif 30.0 <= imc <= 34.9:
        classificacao = "Obesidade grau I"
    elif 35.0 <= imc <= 39.9:
        classificacao = "Obesidade grau II"
    else:
        classificacao = "Obesidade grau III"

    return nome, classificacao