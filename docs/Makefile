.PHONY: dados limpar dashboard test all

dados:
	python -m src.gerar_dados

limpar: dados
	python -m src.limpeza

dashboard:
	streamlit run app/dashboard.py

test:
	pytest -q

all: limpar test dashboard