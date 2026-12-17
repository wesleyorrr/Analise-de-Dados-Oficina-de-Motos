"""KPIs, agregações e insights."""
import pandas as pd


def kpis(df: pd.DataFrame) -> dict:
    return {
        "atendimentos":    len(df),
        "faturamento":     round(df["valor"].sum(), 2),
        "custo_total":     round(df["custo"].sum(), 2),
        "lucro_total":     round(df["lucro"].sum(), 2),
        "ticket_medio":    round(df["valor"].mean(), 2),
        "margem_media_%":  round((df["lucro"] / df["valor"]).mean() * 100, 1),
        "clientes_unicos": df["cliente"].nunique(),
        "mecanicos_ativos": df["mecanico"].nunique(),
    }


def faturamento_mensal(df: pd.DataFrame) -> pd.DataFrame:
    return (df.groupby("ano_mes")
              .agg(faturamento=("valor", "sum"),
                   atendimentos=("id_atendimento", "count"))
              .reset_index()
              .sort_values("ano_mes"))


def ranking_servicos(df: pd.DataFrame) -> pd.DataFrame:
    return (df.groupby("servico")
              .agg(receita=("valor", "sum"),
                   lucro=("lucro", "sum"),
                   atendimentos=("id_atendimento", "count"),
                   ticket_medio=("valor", "mean"))
              .sort_values("lucro", ascending=False)
              .reset_index())


def ranking_mecanicos(df: pd.DataFrame) -> pd.DataFrame:
    return (df.groupby("mecanico")
              .agg(receita=("valor", "sum"),
                   lucro=("lucro", "sum"),
                   atendimentos=("id_atendimento", "count"),
                   ticket_medio=("valor", "mean"))
              .sort_values("receita", ascending=False)
              .reset_index())


def concentracao_receita(df: pd.DataFrame, top_n: int = 20) -> float:
    """% da receita concentrada nos top_n clientes."""
    por_cli = df.groupby("cliente")["valor"].sum().sort_values(ascending=False)
    return round(por_cli.head(top_n).sum() / por_cli.sum() * 100, 1)


def retencao(df: pd.DataFrame) -> dict:
    c = df.groupby("cliente")["id_atendimento"].count()
    return {
        "clientes_1x":          int((c == 1).sum()),
        "clientes_recorrentes": int((c >= 2).sum()),
        "taxa_retorno_%":       round((c >= 2).mean() * 100, 1),
    }


def sazonalidade(df: pd.DataFrame) -> pd.DataFrame:
    return (df.groupby("mes")
              .agg(faturamento=("valor", "sum"),
                   atendimentos=("id_atendimento", "count"))
              .reset_index())


def servicos_mais_realizados(df: pd.DataFrame) -> pd.Series:
    return df["servico"].value_counts()