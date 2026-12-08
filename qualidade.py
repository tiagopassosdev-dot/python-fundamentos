

def taxa_reprovada(total_inspecionado: int, total_reprovada: int) -> float:
    """
    Calcula a taxa de reprovação com base no total inspecionado e no total reprovado.

    Args:
        total_inspecionado (int): O número total de itens inspecionados.
        total_reprovada (int): O número total de itens reprovados.

    Returns:
        float: A taxa de reprovação em porcentagem.
    """
    if total_inspecionado == 0:
        return 0.0  # Evita divisão por zero
    if total_reprovada > total_inspecionado:
        raise ValueError("O total reprovado não pode ser maior que o total inspecionado.")
 
    taxa = (total_reprovada / total_inspecionado) * 100
    return taxa



#taxa = taxa_reprovada(100, 5)
#taxa = taxa_reprovada(200, 150)
#print(f"A taxa de reprovação é: {taxa:.2f}%")



def classificar_defeito(intensidade:int) -> str:
    """
    Classifica a intensidade do defeito com base em um valor inteiro.
    1 a 2 - Leve
    3 - Moderado
    4 a 5 - Grave(reprovado)

    Args:
        intensidade (int): A intensidade do defeito.

    Returns:
        str: A classificação do defeito.
    """
    if intensidade <= 0:
        raise ValueError("A intensidade não pode ser negativa.")
    if intensidade > 5:
        raise ValueError("A intensidade não pode ser maior que 5.")
    elif intensidade <= 2:
        return "Leve"
    elif intensidade == 3:
        return "Moderado"
    else:
        return "Grave"
    
    
    
    
#categoria = classificar_defeito(5)
#print(f"A categoria do defeito é: {categoria}")


def contar_defeitos(lista_defeitos: list) -> dict:
    """
    Conta a quantidade de defeitos.

    Args:
        lista_defeitos (list): Uma lista de defeitos.

    Returns:
        dict: Um dicionário com a contagem de defeitos.
    """
    contagem = {}
    
    for defeitos in lista_defeitos:
        if defeitos in contagem:
            contagem[defeitos] += 1
        else:
            contagem[defeitos] = 1

    
    return contagem

defeitos = ["arranhão", "gota_fria", "amassado", "empeno", "ondulacao", "marca rolo", "marca cilindro", "arranhão", "gota_fria", "amassado"]
defeitozero = []
#contagem_defeitos = contar_defeitos(defeitos)
#print("Contagem de defeitos:", contagem_defeitos)


def contar_lotes_reprovados_aprovados(lotes: list) -> int:
    """
    Conta a quantidade de lotes reprovados e aprovados.

    Args:
        lotes (list): Uma lista de lotes, onde cada lote é representado por um dicionário
                      contendo informações sobre o lote, incluindo a chave 'reprovado'.

    Returns:
        int: A quantidade de lotes reprovados.
    """
    total_reprovados = 0
    total_aprovados = 0
    
    for lote in lotes:
        if lote.get('reprovado', False):
            total_reprovados += 1
        else:
            total_aprovados += 1

    return total_reprovados, total_aprovados

lotes = [
    {'arranhao': 1, 'reprovado': False},
    {'gota_fria': 2, 'reprovado': False},
    {'amassado': 3, 'reprovado': False},
    {'empeno': 4, 'reprovado': True},
    {'ondulacao': 5, 'reprovado': True},
]
total_reprovados, total_aprovados = contar_lotes_reprovados_aprovados(lotes)
print("Total de lotes reprovados:", total_reprovados)  
print("Total de lotes aprovados:", total_aprovados)

def retorno_defeitos_reprovados(lotes: list) -> list:
    """
    Retorna uma lista de defeitos dos lotes reprovados.

    Args:
        lotes (list): Uma lista de lotes, onde cada lote é representado por um dicionário
                      contendo informações sobre o lote, incluindo a chave 'reprovado'.

    Returns:
        list: Uma lista de defeitos dos lotes reprovados.
    """
    defeitos_reprovados = []
    
    for lote in lotes:
        if lote.get('reprovado', False):
            defeitos_reprovados.append(lote)

    return defeitos_reprovados

defeitos_reprovados = retorno_defeitos_reprovados(lotes)
print("Defeitos dos lotes reprovados:", defeitos_reprovados)