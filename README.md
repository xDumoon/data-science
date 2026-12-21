# Data Science — Projetos e Análises

Trabalhos da disciplina de **Data Science** do curso de Engenharia de Software da **UniEVANGÉLICA** (Anápolis-GO), organizados como portfólio: análise exploratória, limpeza de dados e estatística descritiva com Python.

## Stack

- **Python** com **pandas** e **NumPy** (manipulação e análise)
- **Matplotlib** e **Seaborn** (visualização)
- **Regex** (`re`) para limpeza e extração de padrões em texto

## Projetos

| Projeto | Dataset | O que foi feito |
|---|---|---|
| [01 — Term Deposit](projetos/01-term-deposit/) | Bank Target Marketing (~56 mil registros de campanha bancária) | Mapeamento de perfil e propensão de adesão a depósitos a prazo: taxa de conversão por ocupação, estado civil, escolaridade, faixa etária (`pd.cut`), saldo em quartis (`pd.qcut`), tipo/mês de contato, número de ligações, duração da chamada e histórico de campanhas anteriores — 17 análises com `groupby` + agregações |
| [02 — Exploração de Voos](projetos/02-exploracao-de-voos/) | Voos Easemytrip (~300 mil registros) | 26 missões de análise vetorizada (sem loops): auditoria de qualidade, filtros multicritério, precificação por segmento, colunas derivadas com `np.where`, padronização de strings, tratamento de nulos, relatório com `.agg`, crosstab de conexões, detecção de anomalias por percentil e `apply` para regras de negócio |
| [03 — Limpeza e EDA de Nutrientes](projetos/03-limpeza-e-eda-nutrientes/) | Nutrientes de alimentos | Trilha de 16 questões do dado bruto à análise: padronização de colunas, duplicatas, strings numéricas, nulos, regex para extrair medidas, outliers por boxplot e regra do IQR, feature engineering (razão proteína/gordura), top 10, groupby, distribuição e heatmap de correlação. Exporta o CSV limpo |
| [04 — DataStorytelling: Cafe Sales](projetos/04-datastorytelling-cafe-sales/) | Vendas de cafeteria (`dirty_cafe_sales.csv`, 10.005 transações de 2023) | Prova de Data Visualization/DataStorytelling (Fase 03): limpeza e reconstrução de valores (marcadores `ERROR`/`UNKNOWN`, cardápio fixo e relação quantidade × preço), restando 9.064 registros válidos; 6 visualizações com interpretação — barras horizontais de faturamento, dispersão com correlação de Pearson, boxplot, linhas mensais por canal, heatmap de ticket médio e gráfico de Pareto — mais apresentação de 10 slides com insights e recomendações |

## Provas práticas

| Prova | Dataset | O que foi feito |
|---|---|---|
| [Fase 01 — Google Play Store](provas/prova-fase01-google-play-store/) | Apps da Play Store (~10,8 mil registros) | Inspeção, nulos, duplicatas, estatísticas descritivas numéricas e categóricas, filtros/agrupamentos e exportação do resultado |
| [Fase 02 — Airbnb Seattle](provas/prova-fase02-airbnb-seattle/) | Anúncios Airbnb de Seattle | EDA e limpeza: nulos, preço de texto para numérico, padronização de categorias (bairros/tipos de quarto), outliers e erros lógicos, duplicatas, sanity check e visualizações com Seaborn/Matplotlib |

O projeto de **DataStorytelling** da Fase 03 está em [projetos/04-datastorytelling-cafe-sales](projetos/04-datastorytelling-cafe-sales/), com o notebook e a apresentação.

## Como rodar

```bash
pip install pandas numpy matplotlib seaborn
jupyter notebook   # ou abrir os .ipynb no Google Colab
```

Os datasets pequenos estão incluídos nas pastas `datasets/` de cada trabalho. Os datasets grandes **não** foram incluídos:

- **Term Deposit**: `Bank Target Marketing Dataset.csv` (dataset público de marketing bancário — coloque o CSV na pasta do projeto antes de rodar `analise.py`)
- **Voos**: `flights_data.csv` (opções de reserva do Easemytrip — coloque o CSV na pasta do notebook; o arquivo processado gerado tem ~31 MB e também ficou de fora)
- **Google Play Store**: `googleplaystore.csv` (dataset público da Play Store — coloque em `datasets/` na pasta da prova)
- **Cafe Sales**: `dirty_cafe_sales.csv` (coloque em `datasets/` na pasta do projeto 04 antes de rodar o notebook; as saídas e gráficos da execução original estão salvos no notebook)

## Notas honestas

- São trabalhos de disciplina, com enunciados guiados (missões/questões), não projetos de produção.
- Não há modelagem preditiva/machine learning nestes trabalhos: o foco é EDA, limpeza e estatística descritiva.
- Caminhos absolutos pessoais dos notebooks originais foram trocados por caminhos relativos (`datasets/...`) para o repositório rodar em qualquer máquina.
