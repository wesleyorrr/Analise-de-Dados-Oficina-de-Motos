"""Gera notebooks/analise_exploratoria.ipynb — reproduzível.
Uso:  python notebooks/_build_notebook.py
"""
import json
from pathlib import Path

def _lines(text: str) -> list[str]:
    lines = text.strip().split("\n")
    return [l + "\n" for l in lines[:-1]] + [lines[-1]]

def md(text: str) -> dict:
    return {"cell_type": "markdown", "metadata": {}, "source": _lines(text)}

def code(text: str) -> dict:
    return {"cell_type": "code", "metadata": {}, "execution_count": None,
            "outputs": [], "source": _lines(text)}

cells = [

md("""# 🏍️ Análise Exploratória — Oficina de Motos

**Contexto:** base simulada de ~240 atendimentos (jan/2024 – nov/2025) de uma
oficina de motos com 5 mecânicos, 30 clientes e 3 marcas (Honda, Yamaha, Suzuki).

**Perguntas que este notebook responde:**
1. Qual o faturamento, ticket médio e lucro bruto?
2. Quais serviços são mais rentáveis?
3. Existe sazonalidade?
4. Qual a taxa de retorno (retenção) de clientes?
5. Qual a concentração de receita?
6. **Quais problemas de qualidade existem na base e como tratamos?**"""),

code("""import sys, pathlib
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sys.path.append(str(pathlib.Path.cwd().parent))
from src.limpeza import carregar, validar, limpar
from src.analise import (kpis, faturamento_mensal, ranking_servicos,
                         ranking_mecanicos, sazonalidade, retencao,
                         concentracao_receita, margens_negativas)

sns.set_theme(style="whitegrid")
pd.set_option("display.float_format", lambda x: f"{x:,.2f}")
RAW = "../data/raw/base_oficina_motos_simulada.csv"
"""),

md("""## 1. Carga e diagnóstico

A base bruta tem **separador `;`**, **encoding UTF-8 com BOM**, **decimal vírgula** e
**datas `dd/mm/yyyy`**. O `carregar()` já absorve tudo isso. Em seguida
`validar()` conta os problemas de qualidade."""),

code("""bruto = carregar(RAW)
print(f"Shape: {bruto.shape}")
print(f"Período: {bruto['data_atendimento'].min().date()} a "
      f"{bruto['data_atendimento'].max().date()}")
print(f"Colunas: {list(bruto.columns)}\\n")

validar(bruto)
"""),

md("""## 2. Diagnóstico — 5 classes de problema encontradas

| # | Problema | Impacto |
|---|---|---|
| 1 | `cliente_id` mapeia para vários `cliente_nome` | Segmentação errada |
| 2 | `moto_placa` repetida em motos diferentes | Cadastro inconsistente |
| 3 | **5 atendimentos com `lucro_bruto_R$` negativo** — todos de *Troca de bateria* | Preço no prejuízo |
| 4 | 3 atendimentos `Cancelado` | Infla faturamento se não filtrar |
| 5 | `lucro_bruto_R$` pré-calculado | Não confiar em campo derivado |"""),

code("""# (1) cliente_id → vários nomes
nomes_por_cli = (bruto.groupby("cliente_id")["cliente_nome"]
                      .nunique().sort_values(ascending=False))
print("== Clientes com mais de 1 nome ==")
print(nomes_por_cli[nomes_por_cli > 1], "\\n")

# (2) placas repetidas
placas_rep = bruto[bruto["moto_placa"].duplicated(keep=False)].sort_values("moto_placa")
print("== Placas repetidas ==")
print(placas_rep[["atendimento_id","moto_placa","moto_modelo","moto_ano"]].head(10), "\\n")

# (3) margens negativas
print("== Atendimentos com lucro negativo ==")
print(margens_negativas(bruto), "\\n")

# (4) cancelados
print("== Cancelados ==")
print(bruto[bruto["status_atendimento"] == "Cancelado"]
      [["atendimento_id","servico","valor_cobrado_R$","status_atendimento"]])
"""),

md("""## 3. Limpeza

Regras aplicadas em `src/limpeza.py`:

1. **Dedupe** por `atendimento_id`.
2. **Remove nulos** em colunas críticas.
3. **Exclui cancelados** do faturamento (ficam fora da base limpa).
4. **Recalcula `lucro_bruto_R$`** = `valor − custo_total` (não confia no campo).
5. **Normaliza `cliente_nome`** para o mais frequente por `cliente_id`.
6. Gera **derivadas**: `ano`, `mes`, `ano_mes`, `margem_%`.

> Margens negativas **não são removidas** — viram *flag* para a diretoria."""),

code("""limpo = limpar(bruto)
print("Depois da limpeza:")
validar(limpo)
"""),

md("""## 4. KPIs gerais"""),

code("""k = kpis(limpo)
for nome, valor in k.items():
    print(f"{nome:22s} {valor}")
"""),

md("""**Leitura:** faturamento ~R$ 35 mil em 23 meses, ticket médio ~R$ 150,
margem média ~43%, **retenção altíssima** (base de 30 clientes × 237 atendimentos
= ~8 atendimentos/cliente)."""),

md("""## 5. Faturamento mensal"""),

code("""fm = faturamento_mensal(limpo)
fm["faturamento"] = fm["faturamento"].astype(float)

fig, ax = plt.subplots(figsize=(12, 4))
sns.lineplot(data=fm, x="ano_mes", y="faturamento", marker="o", ax=ax)
ax.set_title("Faturamento mensal (R$)")
ax.set_xlabel("Mês"); ax.set_ylabel("R$")
plt.xticks(rotation=60, ha="right")
plt.tight_layout(); plt.show()

display(fm.tail(6))
"""),

md("""## 6. Serviços mais rentáveis"""),

code("""rk = ranking_servicos(limpo)
rk
"""),

code("""fig, axes = plt.subplots(1, 2, figsize=(14, 5))
sns.barplot(data=rk, x="lucro", y="servico", ax=axes[0], palette="viridis")
axes[0].set_title("Lucro total por serviço (R$)")

sns.barplot(data=rk, x="ticket_medio", y="servico", ax=axes[1], palette="crest")
axes[1].set_title("Ticket médio por serviço (R$)")
plt.tight_layout(); plt.show()
"""),

md("""**Insight:** `Revisão geral` e `Suspensão` são os campeões de lucro absoluto.
`Troca de bateria` tem ticket decente mas **margem negativa em 5 casos** — ver
seção 9."""),

md("""## 7. Mecânicos"""),

code("""rm = ranking_mecanicos(limpo)
rm
"""),

code("""fig, ax = plt.subplots(figsize=(10, 4))
sns.barplot(data=rm, x="mecanico", y="receita", ax=ax, palette="flare")
ax.set_title("Receita por mecânico (R$)")
plt.xticks(rotation=20)
plt.tight_layout(); plt.show()
"""),

md("""## 8. Sazonalidade"""),

code("""saz = sazonalidade(limpo)
fig, ax = plt.subplots(figsize=(10, 4))
sns.barplot(data=saz, x="mes", y="faturamento", ax=ax, palette="coolwarm")
ax.set_title("Faturamento por mês do ano (agregado 2024–2025)")
ax.set_xlabel("Mês"); ax.set_ylabel("R$")
plt.tight_layout(); plt.show()
"""),

md("""## 9. Concentração e retenção"""),

code("""print(f"Concentração top 20 clientes: {concentracao_receita(limpo, 20)}%")
print(f"Concentração top 10 clientes: {concentracao_receita(limpo, 10)}%")
print()
for k_, v_ in retencao(limpo).items():
    print(f"{k_:22s} {v_}")
"""),

code("""# Distribuição de atendimentos por cliente
dist = (limpo.groupby("cliente_id").size()
              .value_counts().sort_index())
print("Atendimentos por cliente → qtos clientes têm esse volume:")
print(dist)
"""),

md("""## 10. ⚠️ Insight crítico: `Troca de bateria` com margem negativa

Todos os 5 casos de prejuízo são de **Troca de bateria**. Isso indica que o
**preço cobrado está abaixo do custo total** (peça + mão de obra). Ação:
revisar tabela de preços ou negociar custo da bateria."""),

code("""neg = margens_negativas(limpo)
neg
"""),

md("""## 11. Conclusões e recomendações

**Financeiro:** faturamento ~R$ 35 mil, ticket ~R$ 150, margem ~43%.

**Mix de serviços:** foco em `Revisão geral` (alto lucro) e `Suspensão` (ticket alto).

**Qualidade de dados:** 5 classes de problema tratadas; **3 cancelados**, **5 margens negativas**,
**`CLI014` com vários nomes**, **placa `SIM8381` repetida em motos diferentes**.

**Ações sugeridas:**
1. **Reprecificar `Troca de bateria`** — está no prejuízo em 5 atendimentos.
2. **Padronizar cadastro de clientes** — `CLI014` tem ~9 nomes diferentes.
3. **Validar `moto_placa`** no ato do cadastro (unique constraint).
4. **Filtrar `status_atendimento = Concluído`** em todo relatório financeiro.
5. **Reativar clientes 1x** — a taxa de retorno é alta, mas alguns nunca voltaram.
"""),

code("""resumo = pd.DataFrame({
    "Métrica": ["Atendimentos válidos", "Faturamento (R$)",
                "Ticket médio (R$)", "Lucro bruto (R$)",
                "Margem média (%)", "Clientes únicos",
                "Mecânicos ativos", "Concentração top 20 (%)",
                "Taxa de retorno (%)"],
    "Valor": [k["atendimentos"], k["faturamento"], k["ticket_medio"],
              k["lucro_total"], k["margem_media_%"], k["clientes_unicos"],
              k["mecanicos_ativos"], concentracao_receita(limpo, 20),
              retencao(limpo)["taxa_retorno_%"]],
})
resumo
"""),
]

nb = {
    "cells": cells,
    "metadata": {
        "kernelspec": {"display_name": "Python 3", "language": "python",
                       "name": "python3"},
        "language_info": {"name": "python", "version": "3.11"},
    },
    "nbformat": 4,
    "nbformat_minor": 5,
}

out = Path(__file__).parent / "analise_exploratoria.ipynb"
out.write_text(json.dumps(nb, indent=1, ensure_ascii=False), encoding="utf-8")
print(f"✅ Notebook gerado: {out}")