"""Valida e limpa a base bruta."""
import pandas as pd

OBRIGATORIAS = ["id_atendimento", "data", "servico", "valor", "custo"]


def carregar(caminho: str) -> pd.DataFrame:
    return pd.read_csv(caminho, parse_dates=["data"])


def validar(df: pd.DataFrame) -> dict:
    return {
        "linhas":              len(df),
        "duplicatas_id":       int(df["id_atendimento"].duplicated().sum()),
        "nulos_data":          int(df["data"].isna().sum()),
        "nulos_valor":         int(df["valor"].isna().sum()),
        "valores_negativos":   int((df["valor"] < 0).sum()),
        "tipos_data":          str(df["data"].dtype),
        "tipos_valor":         str(df["valor"].dtype),
    }


def limpar(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df = df.drop_duplicates(subset=["id_atendimento"], keep="first")
    df = df.dropna(subset=OBRIGATORIAS)
    df = df[(df["valor"] > 0) & (df["custo"] >= 0)]

    df["data"]  = pd.to_datetime(df["data"])
    df["valor"] = df["valor"].astype(float)
    df["custo"] = df["custo"].astype(float)

    df["lucro"]   = (df["valor"] - df["custo"]).round(2)
    df["ano"]     = df["data"].dt.year
    df["mes"]     = df["data"].dt.month
    df["ano_mes"] = df["data"].dt.to_period("M").astype(str)

    return df.reset_index(drop=True)


if __name__ == "__main__":
    bruto = carregar("data/raw/atendimentos.csv")
    print("Antes:", validar(bruto))
    limpo = limpar(bruto)
    print("Depois:", validar(limpo))
    limpo.to_csv("data/processed/atendimentos_clean.csv", index=False)
    print(f"Limpo: {len(limpo)} linhas -> data/processed/atendimentos_clean.csv")