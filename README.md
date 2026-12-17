# 🏍️ Oficina de Motos — Analytics

## Contexto
Análise de **~2.500 atendimentos simulados** (2023–2024) de uma oficina de motos
para responder perguntas operacionais e comerciais.

## Perguntas respondidas
1. Qual o faturamento mensal e total?
2. Qual o ticket médio por serviço e por mecânico?
3. Quais serviços concentram lucro?
4. Existe sazonalidade (meses mais fortes)?
5. Qual a taxa de retorno (retenção) de clientes?
6. Qual a concentração de receita (top 20 clientes)?

## Decisões
- Base **simulada** com sujeira controlada (nulos, duplicatas, negativos)
  para demonstrar pipeline de limpeza testável.
- Limpeza isolada em `src/limpeza.py` com função `validar()` para relatório.
- KPIs e agregações em `src/analise.py` reutilizados pelo notebook e dashboard.
- Dashboard em **Streamlit** com filtros de período, serviço e mecânico.

## Métricas
- Faturamento, custo, lucro, ticket médio, margem.
- Concentração top 20 clientes (%).
- Taxa de retorno (% clientes com ≥ 2 atendimentos).
- Sazonalidade por mês.

## Como executar
```bash
pip install -r requirements.txt
python -m src.gerar_dados     # gera data/raw/atendimentos.csv
python -m src.limpeza         # gera data/processed/atendimentos_clean.csv
streamlit run app/dashboard.py
pytest -q