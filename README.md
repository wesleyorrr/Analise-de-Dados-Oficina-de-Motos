# 🏍️ Oficina de Motos — Analytics

## Contexto
Análise de **240 atendimentos** simulados (jan/2024 – nov/2025) de uma
oficina de motos com 5 mecânicos, 30 clientes e 3 marcas (Honda, Yamaha, Suzuki).

## Perguntas respondidas
1. Faturamento, ticket médio e lucro bruto?
2. Quais serviços são mais rentáveis?
3. Existe sazonalidade?
4. Qual a taxa de retorno (retenção)?
5. Qual a concentração de receita?
6. **Quais problemas de qualidade existem na base?**

## Estrutura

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