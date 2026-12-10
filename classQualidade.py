from datetime import date
from collections import defaultdict


class Defeito:
    """
    Representa um defeito cadastrado no sistema.
    """

    def __init__(self, nome: str, descricao: str, foto: str = ""):
        """
        Inicializa um defeito.

        Args:
            nome (str): Nome do defeito.
            descricao (str): Descrição detalhada do defeito.
            foto (str): Caminho ou URL da foto do defeito.
        """
        self.nome = nome
        self.descricao = descricao
        self.foto = foto

    def __str__(self):
        return self.nome


class Inspecao:
    """
    Representa a inspeção de um produto.
    Um produto pode possuir vários defeitos.
    """

    def __init__(
        self,
        produto: str,
        qualidade_produto: int,
        inspetor: str
    ):
        """
        Inicializa uma inspeção.

        Regras de aprovação:

        - Qualidade 1: aceita defeitos de intensidade 1 e 2.
        - Qualidade 2: aceita defeitos de intensidade 1 a 3.
        - Qualidade 3: aceita defeitos de intensidade 1 a 4.
        - Intensidade 5 sempre reprova.

        Args:
            produto (str): Identificação do produto.
            qualidade_produto (int): Grau de qualidade do produto.
            inspetor (str): Nome do inspetor responsável.
        """
        if qualidade_produto not in (1, 2, 3):
            raise ValueError(
                "A qualidade do produto deve ser 1, 2 ou 3."
            )

        self.produto = produto
        self.qualidade_produto = qualidade_produto
        self.inspetor = inspetor

        self.defeitos = []
        self.aprovado = True

    def adicionar_defeito(
        self,
        defeito: Defeito,
        intensidade: int
    ):
        """
        Adiciona um defeito à inspeção.

        Args:
            defeito (Defeito): Defeito encontrado.
            intensidade (int): Intensidade do defeito de 1 a 5.
        """
        if intensidade < 1 or intensidade > 5:
            raise ValueError(
                "A intensidade deve estar entre 1 e 5."
            )

        self.defeitos.append({
            "defeito": defeito,
            "intensidade": intensidade
        })

        self._avaliar_produto()

    def _avaliar_produto(self):
        """
        Avalia automaticamente se o produto
        deve ser aprovado ou reprovado.
        """
        self.aprovado = True

        limite_aceitacao = {
            1: 2,
            2: 3,
            3: 4
        }

        intensidade_maxima = limite_aceitacao[
            self.qualidade_produto
        ]

        for item in self.defeitos:

            intensidade = item["intensidade"]

            if intensidade == 5:
                self.aprovado = False
                return

            if intensidade > intensidade_maxima:
                self.aprovado = False
                return

    def obter_status(self) -> str:
        """
        Retorna o resultado da inspeção.

        Returns:
            str: Aprovado ou Reprovado.
        """
        return "Aprovado" if self.aprovado else "Reprovado"


class Lote:
    """
    Representa um lote de produção.

    Cada lote corresponde a um dia de produção.
    """

    def __init__(self, data_producao: date):
        """
        Inicializa um lote.

        Args:
            data_producao (date): Data de produção.
        """
        self.data_producao = data_producao
        self.inspecoes = []

    def adicionar_inspecao(self, inspecao: Inspecao):
        """
        Adiciona uma inspeção ao lote.

        Args:
            inspecao (Inspecao): Inspeção realizada.
        """
        self.inspecoes.append(inspecao)

    def total_produtos(self) -> int:
        """
        Retorna a quantidade de produtos inspecionados.

        Returns:
            int: Total de produtos.
        """
        return len(self.inspecoes)

    def total_aprovados(self) -> int:
        """
        Retorna a quantidade de produtos aprovados.

        Returns:
            int: Total de aprovados.
        """
        return sum(
            1 for i in self.inspecoes
            if i.aprovado
        )

    def total_reprovados(self) -> int:
        """
        Retorna a quantidade de produtos reprovados.

        Returns:
            int: Total de reprovados.
        """
        return sum(
            1 for i in self.inspecoes
            if not i.aprovado
        )


class ControleQualidade:
    """
    Responsável pelos indicadores e estatísticas de qualidade.
    """

    def __init__(self):
        """
        Inicializa o controle de qualidade.
        """
        self.lotes = []

    def adicionar_lote(self, lote: Lote):
        """
        Adiciona um lote ao controle de qualidade.

        Args:
            lote (Lote): Lote a ser registrado.
        """
        self.lotes.append(lote)

    def taxa_aprovacao_diaria(self, data: date) -> float:
        """
        Calcula a taxa de aprovação de um dia.

        Args:
            data (date): Data desejada.

        Returns:
            float: Taxa de aprovação.
        """
        for lote in self.lotes:

            if lote.data_producao == data:

                total = lote.total_produtos()

                if total == 0:
                    return 0.0

                return (
                    lote.total_aprovados()
                    / total
                ) * 100

        return 0.0

    def taxa_reprovacao_diaria(self, data: date) -> float:
        """
        Calcula a taxa de reprovação de um dia.

        Args:
            data (date): Data desejada.

        Returns:
            float: Taxa de reprovação.
        """
        return 100 - self.taxa_aprovacao_diaria(data)

    def taxa_aprovacao_mensal(
        self,
        ano: int,
        mes: int
    ) -> float:
        """
        Calcula a taxa de aprovação mensal.

        Args:
            ano (int): Ano.
            mes (int): Mês.

        Returns:
            float: Taxa de aprovação.
        """
        total_produtos = 0
        total_aprovados = 0

        for lote in self.lotes:

            if (
                lote.data_producao.year == ano
                and lote.data_producao.month == mes
            ):
                total_produtos += lote.total_produtos()
                total_aprovados += lote.total_aprovados()

        if total_produtos == 0:
            return 0.0

        return (
            total_aprovados
            / total_produtos
        ) * 100

    def taxa_reprovacao_mensal(
        self,
        ano: int,
        mes: int
    ) -> float:
        """
        Calcula a taxa de reprovação mensal.

        Args:
            ano (int): Ano.
            mes (int): Mês.

        Returns:
            float: Taxa de reprovação.
        """
        return 100 - self.taxa_aprovacao_mensal(
            ano,
            mes
        )

    def taxa_aprovacao_anual(self, ano: int) -> float:
        """
        Calcula a taxa de aprovação anual.

        Args:
            ano (int): Ano.

        Returns:
            float: Taxa de aprovação.
        """
        total_produtos = 0
        total_aprovados = 0

        for lote in self.lotes:

            if lote.data_producao.year == ano:

                total_produtos += lote.total_produtos()
                total_aprovados += lote.total_aprovados()

        if total_produtos == 0:
            return 0.0

        return (
            total_aprovados
            / total_produtos
        ) * 100

    def taxa_reprovacao_anual(self, ano: int) -> float:
        """
        Calcula a taxa de reprovação anual.

        Args:
            ano (int): Ano.

        Returns:
            float: Taxa de reprovação.
        """
        return 100 - self.taxa_aprovacao_anual(ano)

    def contar_defeitos_por_tipo(self) -> dict:
        """
        Conta defeitos por tipo.

        Returns:
            dict: Quantidade de ocorrências por defeito.
        """
        contagem = defaultdict(int)

        for lote in self.lotes:

            for inspecao in lote.inspecoes:

                for item in inspecao.defeitos:

                    defeito = item["defeito"]

                    contagem[defeito.nome] += 1

        return dict(contagem)

    def contar_defeitos_por_intensidade(self) -> dict:
        """
        Conta defeitos por intensidade.

        Returns:
            dict: Quantidade de ocorrências por intensidade.
        """
        contagem = defaultdict(int)

        for lote in self.lotes:

            for inspecao in lote.inspecoes:

                for item in inspecao.defeitos:

                    intensidade = item["intensidade"]

                    contagem[intensidade] += 1

        return dict(contagem)