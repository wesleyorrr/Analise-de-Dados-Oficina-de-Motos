import streamlit as st
import plotly.express as px
import sys, pathlib
sys.path.append(str(pathlib.Path(__file__).resolve().parents[1]))

from src.limpeza import carregar, limpar
from src.analise import (kpis, faturamento_mensal, ranking_servicos,
                         ranking_mecanicos, retencao, concentracao_receita,
                         margens_negativas)

st.set_page_config(page_title="Oficina de Motos — Analytics", layout="wide")

@st.cache_data
def dados():
    return limpar(carregar("data/raw/base_oficina_motos_simulada.csv"))

df = dados()
st.title("🏍️ Oficina de Motos — Dashboard")

c1, c2, c3 = st.columns(3)
ini, fim = c1.date_input("Período", [df["data_atendimento"].min(),
                                      df["data_atendimento"].max()])
serv = c2.multiselect("Serviço", sorted(df["servico"].unique()),
                      default=sorted(df["servico"].unique()))
mec  = c3.multiselect("Mecânico", sorted(df["mecanico"].unique()),
                      default=sorted(df["mecanico"].unique()))

f = df[(df["data_atendimento"].dt.date >= ini) &
       (df["data_atendimento"].dt.date <= fim) &
       df["servico"].isin(serv) & df["mecanico"].isin(mec)]

k = kpis(f)
a, b, c, d = st.columns(4)
a.metric("Faturamento",  f"R$ {k['faturamento']:,.2f}")
b.metric("Ticket médio", f"R$ {k['ticket_medio']:,.2f}")
c.metric("Lucro",        f"R$ {k['lucro_total']:,.2f}")
d.metric("Atendimentos", k["atendimentos"])

st.subheader("Faturamento mensal")
fm = faturamento_mensal(f)
fm["faturamento"] = fm["faturamento"].astype(float)
st.plotly_chart(px.line(fm, x="ano_mes", y="faturamento", markers=True),
                use_container_width=True)

col_a, col_b = st.columns(2)
with col_a:
    st.subheader("Serviços mais rentáveis")
    rk = ranking_servicos(f)
    st.plotly_chart(px.bar(rk.head(10), x="lucro", y="servico",
                           orientation="h"), use_container_width=True)
with col_b:
    st.subheader("Faturamento por mecânico")
    rm = ranking_mecanicos(f)
    st.plotly_chart(px.bar(rm, x="mecanico", y="receita"),
                    use_container_width=True)

st.subheader("⚠️ Qualidade / regras de negócio")
mn = margens_negativas(df)
st.write(f"- Margens negativas (venda abaixo do custo): **{len(mn)}** atendimentos")
st.dataframe(mn, use_container_width=True)
r = retencao(f)
st.write(f"- Concentração top 20 clientes: **{concentracao_receita(f)}%**")
st.write(f"- Taxa de retorno: **{r['taxa_retorno_%']}%** "
         f"({r['clientes_recorrentes']} recorrentes / {r['clientes_1x']} únicos)")