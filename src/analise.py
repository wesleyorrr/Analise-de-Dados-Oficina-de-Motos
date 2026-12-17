import pandas as pd


def kpis(df: pd.DataFrame) -> dict:
    return {
        "atendimentos":    len(df),
        "faturamento":     round(df["valor_cobrado_R$"].sum(), 2),
        "custo_total":     round(df["custo_total_R$"].sum(), 2),
        "lucro_total":     round(df["lucro_bruto_R$"].sum(), 2),
        "ticket_medio":    round(df["valor_cobrado_R$"].mean(), 2),
        "margem_media_%":  round((df["lucro_bruto_R$"] / df["valor_cobrado_R$"]).mean() * 100, 1),
        "clientes_unicos": df["cliente_id"].nunique(),
        "motos_unicas":    df["moto_placa"].nunique(),
        "mecanicos_ativos": df["mecanico"].nunique(),
    }


def faturamento_mensal(df):
    return (df.groupby("ano_mes")
              .agg(faturamento=("valor_cobrado_R$", "sum"),
                   lucro=("lucro_bruto_R$", "sum"),
                   atendimentos=("atendimento_id", "count"))
              .reset_index().sort_values("ano_mes"))


def ranking_servicos(df):
    return (df.groupby("servico")
              .agg(receita=("valor_cobrado_R$", "sum"),
                   lucro=("lucro_bruto_R$", "sum"),
                   atendimentos=("atendimento_id", "count"),
                   ticket_medio=("valor_cobrado_R$", "mean"))
              .sort_values("lucro", ascending=False).reset_index())


def ranking_mecanicos(df):
    return (df.groupby("mecanico")
              .agg(receita=("valor_cobrado_R$", "sum"),
                   lucro=("lucro_bruto_R$", "sum"),
                   atendimentos=("atendimento_id", "count"),
                   ticket_medio=("valor_cobrado_R$", "mean"))
              .sort_values("receita", ascending=False).reset_index())


def concentracao_receita(df, top_n: int = 20) -> float:
    por_cli = df.groupby("cliente_id")["valor_cobrado_R$"].sum().sort_values(ascending=False)
    return round(por_cli.head(top_n).sum() / por_cli.sum() * 100, 1)


def retencao(df) -> dict:
    c = df.groupby("cliente_id")["atendimento_id"].count()
    return {
        "clientes_1x":          int((c == 1).sum()),
        "clientes_recorrentes": int((c >= 2).sum()),
        "taxa_retorno_%":       round((c >= 2).mean() * 100, 1),
    }


def sazonalidade(df):
    return (df.groupby("mes")
              .agg(faturamento=("valor_cobrado_R$", "sum"),
                   atendimentos=("atendimento_id", "count"))
              .reset_index())


def margens_negativas(df):
    """Atendimentos vendidos abaixo do custo (regra de negócio violada)."""
    return df[df["lucro_bruto_R$"] < 0][
        ["atendimento_id", "servico", "valor_cobrado_R$", "custo_total_R$", "lucro_bruto_R$"]
    ]