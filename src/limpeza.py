"""Limpa a base real da oficina (CSV ; com BOM e decimal vírgula)."""
import pandas as pd

OBRIGATORIAS = ["atendimento_id", "data_atendimento",
                "servico", "custo_total_R$", "valor_cobrado_R$"]


def carregar(caminho: str) -> pd.DataFrame:
    return pd.read_csv(
        caminho,
        sep=";",
        encoding="utf-8-sig",       # remove BOM
        decimal=",",
        thousands=".",
        parse_dates=["data_atendimento"],
        dayfirst=True,              # dd/mm/yyyy
    )


def validar(df: pd.DataFrame) -> dict:
    return {
        "linhas":                        len(df),
        "duplicatas_id":                 int(df["atendimento_id"].duplicated().sum()),
        "nulos_data":                    int(df["data_atendimento"].isna().sum()),
        "nulos_valor":                   int(df["valor_cobrado_R$"].isna().sum()),
        "cancelados":                    int((df["status_atendimento"] == "Cancelado").sum()),
        "lucro_negativo":                int((df["lucro_bruto_R$"] < 0).sum()),
        "clientes_com_nomes_distintos":  int(df.groupby("cliente_id")["cliente_nome"]
                                               .nunique().gt(1).sum()),
        "placas_repetidas":              int(df["moto_placa"].duplicated().sum()),
    }


def limpar(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    # 1) dedupe por id do atendimento
    df = df.drop_duplicates(subset=["atendimento_id"], keep="first")

    # 2) nulos em colunas críticas
    df = df.dropna(subset=OBRIGATORIAS)

    # 3) regra de negócio: excluir cancelados da receita
    df["status_atendimento"] = df["status_atendimento"].str.strip()
    df = df[df["status_atendimento"] == "Concluído"]

    # 4) recalcular lucro (não confiar no campo pré-calculado)
    df["lucro_bruto_R$"] = (df["valor_cobrado_R$"] - df["custo_total_R$"]).round(2)

    # 5) normalizar nome do cliente: manter o mais frequente por cliente_id
    nomes = (df.groupby(["cliente_id", "cliente_nome"])
               .size().reset_index(name="n")
               .sort_values("n", ascending=False)
               .drop_duplicates("cliente_id")
               .set_index("cliente_id")["cliente_nome"])
    df["cliente_nome"] = df["cliente_id"].map(nomes)

    # 6) derivadas
    df["data_atendimento"] = pd.to_datetime(df["data_atendimento"])
    df["ano"]     = df["data_atendimento"].dt.year
    df["mes"]     = df["data_atendimento"].dt.month
    df["ano_mes"] = df["data_atendimento"].dt.to_period("M").astype(str)
    df["margem_%"] = ((df["lucro_bruto_R$"] / df["valor_cobrado_R$"]) * 100).round(1)

    return df.reset_index(drop=True)


if __name__ == "__main__":
    bruto = carregar("data/raw/base_oficina_motos_simulada.csv")
    print("Antes:", validar(bruto))
    limpo = limpar(bruto)
    print("Depois:", validar(limpo))
    limpo.to_csv("data/processed/atendimentos_clean.csv", index=False)
    print(f"Limpo: {len(limpo)} linhas -> data/processed/atendimentos_clean.csv")