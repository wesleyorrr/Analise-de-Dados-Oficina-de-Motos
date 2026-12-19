# Projeto Power BI — Oficina de Motocicletas | Dark Premium

## Páginas propostas
1. **Visão Executiva:** cartões de Faturamento, Lucro Bruto, Margem Bruta %, Atendimentos Concluídos e Ticket Médio; linha de faturamento mensal; barras de faturamento por serviço; filtros de período, serviço e mecânico.
2. **Financeiro:** faturamento, custo de peças, mão de obra, custo total, lucro; matriz por serviço; formas de pagamento; evolução mensal e variação MoM.
3. **Operações:** atendimentos por mecânico, serviços, cancelamentos e taxa de cancelamento. Não calcular produtividade por hora sem duração.
4. **Clientes e Motos:** clientes atendidos, receita por cliente, frequência e análises por marca/modelo. Recorrência deve ser interpretada com cautela por se tratar de simulação.
5. **Peças e Serviços:** itens mais utilizados, serviços associados e volume por item. Não apresentar saldo de estoque nem custo unitário por peça.

## Direção visual
Tela 16:9 (1280x720), fundo azul-marinho escuro, cartões em tons de azul/cinza, verde para resultado positivo e âmbar para atenção. No máximo 5–7 visuais por página. Incluir navegação, painel lateral de filtros e tooltips. Evitar gráficos 3D e excesso de cores.

## Montagem no Power BI Desktop
1. Extraia o ZIP em uma pasta local.
2. Obter Dados > Texto/CSV e importe os arquivos CSV do pacote.
3. Confirme delimitador ;, codificação UTF-8 e localidade Português (Brasil); revise tipos de data e moeda.
4. Crie os relacionamentos conforme Modelo_e_Relacionamentos.md.
5. Crie uma tabela em branco chamada Medidas e adicione as expressões do arquivo Medidas_DAX.dax, uma por vez.
6. Marque DimData como tabela de datas usando a coluna Data; ordene MesNome por MesNumero.
7. Monte as páginas conforme a estrutura acima e salve como Oficina_Motocicletas.pbix.

YoY pode ficar em branco em períodos sem comparação equivalente; isso é esperado.
