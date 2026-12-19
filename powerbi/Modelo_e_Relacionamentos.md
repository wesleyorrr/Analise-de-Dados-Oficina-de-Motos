# Modelo de dados — Oficina de Motocicletas

## Granularidade
Uma linha em FatoAtendimento representa um atendimento. A tabela PonteAtendimentoPeca contém uma linha por peça usada no atendimento. Não misture somas financeiras da fato com contagem/linhas da ponte no mesmo visual sem controlar a granularidade: isso pode duplicar valores.

## Relacionamentos (1:*; filtro em direção única)
- DimData[DataKey] -> FatoAtendimento[DataKey]
- DimCliente[ClienteID] -> FatoAtendimento[ClienteID]
- DimMoto[MotoID] -> FatoAtendimento[MotoID]
- DimServico[Servico] -> FatoAtendimento[Servico]
- DimMecanico[Mecanico] -> FatoAtendimento[Mecanico]
- DimPagamento[FormaPagamento] -> FatoAtendimento[FormaPagamento]
- FatoAtendimento[AtendimentoID] -> PonteAtendimentoPeca[AtendimentoID]

## Configuração
Importe os CSVs com delimitador ;, UTF-8 e localidade Português (Brasil). Marque DimData como tabela de datas usando Data. Ordene MesNome por MesNumero. Formate valores como R$ e margens/taxas como percentual. Oculte chaves técnicas.

## Qualidade e limitações
- Dados inteiramente fictícios para treinamento/portfólio.
- A dimensão de motos usa MotoID como chave substituta, pois uma placa fictícia pode aparecer associada a mais de uma combinação de marca/modelo/ano na simulação.
- A origem tinha nomes variáveis para o mesmo cliente_id; nesta versão, cada ID recebeu um nome estável (primeiro nome observado). Validar cadastro mestre em dados reais.
- Placas SIM são identificadores fictícios.
- A origem não informa quantidade nem custo unitário por peça; não calcular custo unitário ou saldo de estoque.
- Não há duração de serviço, metas ou estoque atual; não criar indicadores para esses atributos.
- LucroBruto = valor cobrado menos custo de peças e mão de obra, antes de despesas fixas, impostos e outras despesas.
