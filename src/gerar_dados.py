"""Gera base simulada de oficina de motos com todas as colunas do escopo.
Colunas: id_atendimento, data, cliente, moto, servico, pecas, custo, valor,
pagamento, mecanico.
"""
import numpy as np
import pandas as pd
from pathlib import Path

rng = np.random.default_rng(42)
OUT = Path("data/raw/atendimentos.csv")
OUT.parent.mkdir(parents=True, exist_ok=True)

N = 2500

# serviço -> (valor_min, valor_max, custo_ratio, peso, peças possíveis)
SERVICOS = {
    "Troca de óleo":     ( 80,  130, 0.45, 0.22, ["Óleo 20W50", "Filtro de óleo"]),
    "Revisão geral":     (200,  350, 0.40, 0.15, ["Kit revisão", "Vela", "Filtro de ar"]),
    "Troca de pneu":     (350,  600, 0.65, 0.12, ["Pneu dianteiro", "Pneu traseiro", "Câmara"]),
    "Troca de corrente": (150,  260, 0.60, 0.10, ["Kit corrente/coroa", "Óleo lubrificante"]),
    "Alinhamento":       ( 80,  150, 0.30, 0.10, ["Nenhuma", "Calibragem"]),
    "Elétrica":          (120,  300, 0.40, 0.10, ["Bateria", "Retificador", "Lâmpada"]),
    "Freio":             (150,  280, 0.50, 0.12, ["Pastilha de freio", "Disco", "Fluido DOT4"]),
    "Suspensão":         (250,  500, 0.55, 0.05, ["Retentor", "Óleo de bengala", "Mola"]),
    "Motor (retífica)":  (900, 1800, 0.55, 0.04, ["Kit pistão", "Junta", "Rolamento"]),
}

MECANICOS  = ["Carlos", "Fernanda", "João", "Marcos", "Ana"]
MODELOS    = ["CG 160", "Biz 125", "XRE 300", "Factor 150", "Fan 160",
              "NXR 160 Bros", "Pop 110i", "Titan 160", "YBR 125", "Twister 250"]
PAGAMENTOS = ["PIX", "Cartão de Débito", "Cartão de Crédito", "Dinheiro", "Boleto"]
PESOS_PAG  = [0.40, 0.25, 0.20, 0.10, 0.05]

# sazonalidade: dez/jan mais cheios
PESOS_MES = np.array([1.10, 0.95, 0.95, 0.90, 0.95, 0.90,
                      0.95, 1.00, 1.05, 1.10, 1.15, 1.20])
PESOS_MES = PESOS_MES / PESOS_MES.sum()


def gerar_datas(n: int) -> pd.DatetimeIndex:
    anos  = rng.choice([2023, 2024], size=n, p=[0.45, 0.55])
    meses = rng.choice(np.arange(1, 13), size=n, p=PESOS_MES)
    datas = []
    for a, m in zip(anos, meses):
        dias = pd.Period(f"{a}-{m:02d}").days_in_month
        datas.append(pd.Timestamp(a, m, int(rng.integers(1, dias + 1))))
    return pd.DatetimeIndex(datas)


# clientes com repetição (para análise de retenção)
ids_cli   = [f"CLI{i:04d}" for i in range(1, 401)]
pesos_cli = rng.pareto(1.5, len(ids_cli)) + 0.5
pesos_cli = pesos_cli / pesos_cli.sum()

servicos = rng.choice(list(SERVICOS), N, p=[v[3] for v in SERVICOS.values()])

df = pd.DataFrame({
    "id_atendimento": [f"AT{i:05d}" for i in range(1, N + 1)],
    "data":           gerar_datas(N),
    "cliente":        rng.choice(ids_cli, N, p=pesos_cli),
    "moto":           rng.choice(MODELOS, N),
    "servico":        servicos,
    "mecanico":       rng.choice(MECANICOS, N),
    "pagamento":      rng.choice(PAGAMENTOS, N, p=PESOS_PAG),
})

df["valor"] = df["servico"].map(lambda s: round(rng.uniform(*SERVICOS[s][:2]), 2))
df["custo"] = df.apply(
    lambda r: round(r["valor"] * SERVICOS[r["servico"]][2] * rng.uniform(0.85, 1.15), 2),
    axis=1,
)
df["pecas"] = df["servico"].map(
    lambda s: ", ".join(rng.choice(SERVICOS[s][4],
                                    size=rng.integers(1, 3), replace=False))
)

# --- sujeira controlada para a Etapa 3 ter o que limpar ---
df.loc[rng.choice(df.index, 20, replace=False), "valor"] = np.nan
df.loc[rng.choice(df.index, 10, replace=False), "data"]  = pd.NaT
neg = rng.choice(df.index, 8, replace=False)
df.loc[neg, "valor"] = -df.loc[neg, "valor"].abs()
df = pd.concat([df, df.sample(15, random_state=1)], ignore_index=True)  # duplicatas

df.to_csv(OUT, index=False)
print(f"Gerado: {len(df)} linhas -> {OUT}")