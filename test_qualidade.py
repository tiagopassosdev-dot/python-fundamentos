"""
Testes unitários para o módulo de qualidade.

Executar:

    pytest -v
"""

from datetime import date

import pytest

from classQualidade import Defeito, Inspecao, Lote, ControleQualidade


# ============================================================
# TESTES DA CLASSE DEFEITO
# ============================================================

def test_deve_criar_defeito():
    """
    Verifica se um defeito é criado corretamente.
    """
    defeito = Defeito(
        nome="Arranhão",
        descricao="Risco superficial",
        foto="arranhao.jpg"
    )

    assert defeito.nome == "Arranhão"
    assert defeito.descricao == "Risco superficial"
    assert defeito.foto == "arranhao.jpg"


def test_str_deve_retornar_nome_do_defeito():
    """
    Verifica se o método __str__ retorna o nome do defeito.
    """
    defeito = Defeito(
        nome="Empeno",
        descricao="Produto empenado",
        foto="empeno.jpg"
    )

    assert str(defeito) == "Empeno"
    
    # ============================================================
# TESTES DA CLASSE INSPECAO
# ============================================================

def test_deve_criar_inspecao():
    """
    Verifica se uma inspeção é criada corretamente.
    """
    inspecao = Inspecao(
        produto="P001",
        qualidade_produto=1,
        inspetor="João"
    )

    assert inspecao.produto == "P001"
    assert inspecao.qualidade_produto == 1
    assert inspecao.inspetor == "João"
    assert inspecao.aprovado is True
    assert len(inspecao.defeitos) == 0


def test_deve_lancar_erro_para_qualidade_invalida():
    """
    Verifica se é lançada exceção para qualidade inválida.
    """
    with pytest.raises(ValueError):
        Inspecao(
            produto="P001",
            qualidade_produto=4,
            inspetor="João"
        )


def test_deve_adicionar_defeito():
    """
    Verifica se um defeito é adicionado à inspeção.
    """
    defeito = Defeito(
        "Arranhão",
        "Risco superficial"
    )

    inspecao = Inspecao(
        "P001",
        1,
        "João"
    )

    inspecao.adicionar_defeito(
        defeito,
        intensidade=1
    )

    assert len(inspecao.defeitos) == 1


def test_deve_lancar_erro_para_intensidade_menor_que_um():
    """
    Verifica se é lançada exceção para intensidade menor que 1.
    """
    defeito = Defeito(
        "Arranhão",
        "Risco superficial"
    )

    inspecao = Inspecao(
        "P001",
        1,
        "João"
    )

    with pytest.raises(ValueError):
        inspecao.adicionar_defeito(
            defeito,
            intensidade=0
        )


def test_deve_lancar_erro_para_intensidade_maior_que_cinco():
    """
    Verifica se é lançada exceção para intensidade maior que 5.
    """
    defeito = Defeito(
        "Arranhão",
        "Risco superficial"
    )

    inspecao = Inspecao(
        "P001",
        1,
        "João"
    )

    with pytest.raises(ValueError):
        inspecao.adicionar_defeito(
            defeito,
            intensidade=6
        )


def test_produto_qualidade_1_aprova_intensidade_2():
    """
    Produto de qualidade 1 deve aceitar defeitos
    até intensidade 2.
    """
    defeito = Defeito(
        "Arranhão",
        "Risco superficial"
    )

    inspecao = Inspecao(
        "P001",
        1,
        "João"
    )

    inspecao.adicionar_defeito(defeito, 2)

    assert inspecao.aprovado is True


def test_produto_qualidade_1_reprova_intensidade_3():
    """
    Produto de qualidade 1 deve reprovar
    defeitos acima da intensidade 2.
    """
    defeito = Defeito(
        "Empeno",
        "Produto empenado"
    )

    inspecao = Inspecao(
        "P001",
        1,
        "João"
    )

    inspecao.adicionar_defeito(defeito, 3)

    assert inspecao.aprovado is False


def test_produto_qualidade_2_aprova_intensidade_3():
    """
    Produto de qualidade 2 deve aceitar
    intensidade até 3.
    """
    defeito = Defeito(
        "Empeno",
        "Produto empenado"
    )

    inspecao = Inspecao(
        "P001",
        2,
        "João"
    )

    inspecao.adicionar_defeito(defeito, 3)

    assert inspecao.aprovado is True


def test_produto_qualidade_3_aprova_intensidade_4():
    """
    Produto de qualidade 3 deve aceitar
    intensidade até 4.
    """
    defeito = Defeito(
        "Empeno",
        "Produto empenado"
    )

    inspecao = Inspecao(
        "P001",
        3,
        "João"
    )

    inspecao.adicionar_defeito(defeito, 4)

    assert inspecao.aprovado is True


def test_intensidade_5_reprova_qualquer_produto():
    """
    Intensidade 5 deve reprovar qualquer produto.
    """
    defeito = Defeito(
        "Trinca",
        "Trinca estrutural"
    )

    inspecao = Inspecao(
        "P001",
        3,
        "João"
    )

    inspecao.adicionar_defeito(defeito, 5)

    assert inspecao.aprovado is False


def test_status_aprovado():
    """
    Verifica retorno de status aprovado.
    """
    defeito = Defeito(
        "Arranhão",
        "Risco superficial"
    )

    inspecao = Inspecao(
        "P001",
        1,
        "João"
    )

    inspecao.adicionar_defeito(defeito, 1)

    assert inspecao.obter_status() == "Aprovado"


def test_status_reprovado():
    """
    Verifica retorno de status reprovado.
    """
    defeito = Defeito(
        "Trinca",
        "Trinca estrutural"
    )

    inspecao = Inspecao(
        "P001",
        3,
        "João"
    )

    inspecao.adicionar_defeito(defeito, 5)

    assert inspecao.obter_status() == "Reprovado"


# ============================================================
# TESTES DA CLASSE LOTE
# ============================================================

def test_deve_adicionar_inspecao_ao_lote():
    """
    Verifica se uma inspeção é adicionada ao lote.
    """
    lote = Lote(date.today())

    inspecao = Inspecao(
        "P001",
        1,
        "João"
    )

    lote.adicionar_inspecao(inspecao)

    assert len(lote.inspecoes) == 1


def test_total_produtos():
    """
    Verifica a contagem total de produtos no lote.
    """
    lote = Lote(date.today())

    lote.adicionar_inspecao(
        Inspecao("P001", 1, "João")
    )

    lote.adicionar_inspecao(
        Inspecao("P002", 1, "Maria")
    )

    assert lote.total_produtos() == 2


def test_total_aprovados_e_reprovados():
    """
    Verifica a contagem de produtos aprovados
    e reprovados no lote.
    """
    defeito = Defeito(
        "Trinca",
        "Trinca estrutural"
    )

    aprovado = Inspecao(
        "P001",
        1,
        "João"
    )

    reprovado = Inspecao(
        "P002",
        1,
        "Maria"
    )

    reprovado.adicionar_defeito(
        defeito,
        intensidade=5
    )

    lote = Lote(date.today())

    lote.adicionar_inspecao(aprovado)
    lote.adicionar_inspecao(reprovado)

    assert lote.total_aprovados() == 1
    assert lote.total_reprovados() == 1


# ============================================================
# TESTES DA CLASSE CONTROLEQUALIDADE
# ============================================================

def test_deve_adicionar_lote():
    """
    Verifica se um lote é adicionado ao controle.
    """
    controle = ControleQualidade()

    lote = Lote(date.today())

    controle.adicionar_lote(lote)

    assert len(controle.lotes) == 1


def test_taxa_aprovacao_diaria():
    """
    Verifica cálculo da taxa de aprovação diária.
    """
    data = date.today()

    lote = Lote(data)

    lote.adicionar_inspecao(
        Inspecao("P001", 1, "João")
    )

    lote.adicionar_inspecao(
        Inspecao("P002", 1, "Maria")
    )

    controle = ControleQualidade()
    controle.adicionar_lote(lote)

    assert controle.taxa_aprovacao_diaria(data) == 100


def test_contar_defeitos_por_tipo():
    """
    Verifica a contagem de defeitos por tipo.
    """
    arranhao = Defeito(
        "Arranhão",
        "Risco superficial"
    )

    inspecao = Inspecao(
        "P001",
        3,
        "João"
    )

    inspecao.adicionar_defeito(arranhao, 1)
    inspecao.adicionar_defeito(arranhao, 2)

    lote = Lote(date.today())
    lote.adicionar_inspecao(inspecao)

    controle = ControleQualidade()
    controle.adicionar_lote(lote)

    resultado = controle.contar_defeitos_por_tipo()

    assert resultado["Arranhão"] == 2


def test_contar_defeitos_por_intensidade():
    """
    Verifica a contagem de defeitos por intensidade.
    """
    defeito = Defeito(
        "Arranhão",
        "Risco superficial"
    )

    inspecao = Inspecao(
        "P001",
        3,
        "João"
    )

    inspecao.adicionar_defeito(defeito, 1)
    inspecao.adicionar_defeito(defeito, 1)
    inspecao.adicionar_defeito(defeito, 3)

    lote = Lote(date.today())
    lote.adicionar_inspecao(inspecao)

    controle = ControleQualidade()
    controle.adicionar_lote(lote)

    resultado = controle.contar_defeitos_por_intensidade()

    assert resultado[1] == 2
    assert resultado[3] == 1